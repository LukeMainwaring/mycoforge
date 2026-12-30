"""Tests for fetch.py. No network: yt-dlp is replaced where main() runs."""

import importlib.util
import sys
from pathlib import Path

import pytest

FETCH = Path(__file__).resolve().parent / "fetch.py"

# Loaded by path: the skill directory isn't a package.
_spec = importlib.util.spec_from_file_location("transcript_fetch", FETCH)
fetch = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fetch)


def test_pick_prefers_regional_manual_track():
    meta = {
        "subtitles": {"en-US": [{}], "live_chat": [{}]},
        "automatic_captions": {"en-orig": [{}], "en": [{}]},
    }
    assert fetch.pick_caption_track(meta, "en") == ("en-US", "subtitles", "youtube-manual")


def test_pick_exact_manual_before_regional():
    meta = {"subtitles": {"en-GB": [{}], "en": [{}]}}
    assert fetch.pick_caption_track(meta, "en")[0] == "en"


def test_pick_original_language_asr():
    meta = {"subtitles": {}, "automatic_captions": {"en-orig": [{}], "en": [{}], "fr": [{}]}}
    assert fetch.pick_caption_track(meta, "en") == (
        "en-orig", "automatic_captions", "youtube-auto")


def test_pick_flags_machine_translation():
    meta = {"automatic_captions": {"es-orig": [{}], "es": [{}], "en": [{}]}}
    assert fetch.pick_caption_track(meta, "en")[2] == "youtube-auto-translated"


def test_pick_none_when_language_missing():
    assert fetch.pick_caption_track({"automatic_captions": {"de-orig": [{}]}}, "en") is None
    assert fetch.pick_caption_track({}, "en") is None


VTT = """WEBVTT
Kind: captions
Language: en

00:00:01.000 --> 00:00:03.000
hello &lt;c&gt;there&lt;/c&gt;

00:00:03.000 --> 00:00:05.000 align:start position:0%
hello there
<00:00:03.500><c>general</c> kenobi

00:00:05.000 --> 00:00:07.000
general kenobi
"""


def test_parse_vtt_strips_tags_and_keeps_lines():
    cues = fetch.parse_vtt(VTT)
    assert [c[2] for c in cues] == [
        ["hello there"], ["hello there", "general kenobi"], ["general kenobi"]]
    assert cues[1][0] == 3.0


def test_rolling_window_repeats_collapse():
    timed = fetch.cues_to_timed_lines(fetch.parse_vtt(VTT))
    assert timed == [(1.0, "hello there"), (3.0, "general kenobi")]


def test_distant_repeat_is_kept():
    cues = [(0.0, 1.0, ["Yeah."]), (1.0, 2.0, ["so the point is"]),
            (2.0, 3.0, ["it compounds"]), (3.0, 4.0, ["right"]),
            (4.0, 5.0, ["Yeah."])]
    lines = [ln for _, ln in fetch.cues_to_timed_lines(cues)]
    assert lines.count("Yeah.") == 2


def test_parse_vtt_drops_cue_numbers_and_notes():
    vtt = ("WEBVTT\n\nNOTE made by hand\n\n1\n00:00:01.000 --> 00:00:02.000\n42\n\n"
           "2\n00:00:02.000 --> 00:00:03.000\nNOTE this well\n")
    assert [c[2] for c in fetch.parse_vtt(vtt)] == [["42"], ["NOTE this well"]]


def test_parse_vtt_keeps_text_after_a_padding_line():
    vtt = "WEBVTT\n\n00:00:01.000 --> 00:00:02.000 align:start\n \nhello\n"
    assert [c[2] for c in fetch.parse_vtt(vtt)] == [["hello"]]


def test_parse_vtt_accepts_times_without_hours():
    cues = fetch.parse_vtt("WEBVTT\n\n01:02.500 --> 01:03.000\nhi\n")
    assert cues == [(62.5, 63.0, ["hi"])]


def test_unpunctuated_captions_still_get_paragraphs():
    cues = [(i * 3.0, i * 3.0 + 3, [f"line {i} with no stop anywhere in it"])
            for i in range(200)]
    paragraphs = fetch.cues_to_prose(cues).split("\n\n")
    assert len(paragraphs) > 5
    assert all(p.startswith("[") and len(p.split()) < 350 for p in paragraphs)
    # Every word survives, in order.
    words = " ".join(p.split("] ", 1)[1] for p in paragraphs)
    assert words == " ".join(c[2][0] for c in cues)


def test_sentence_across_cues_keeps_its_first_time():
    merged = fetch.merge_unterminated([(1.0, "it starts"), (2.0, "and ends."), (3.0, "Next.")])
    assert merged == [(1.0, "it starts and ends."), (3.0, "Next.")]


def test_speaker_turns_are_marked():
    cues = [(0.0, 1.0, [">> Why?"]), (1.0, 2.0, [">> Because."])]
    assert fetch.cues_to_prose(cues) == "[0:00] Why?\n\n— [0:01] Because."


def test_clip_leaves_out_cues_that_only_touch_it():
    cues = [(0.0, 10.0, ["a"]), (10.0, 20.0, ["b"]), (20.0, 30.0, ["c"])]
    assert [c[2] for c in fetch.slice_cues(cues, 10, 20)] == [["b"]]


def test_safe_stem_removes_every_path_breaker():
    assert not set("[]#^|:/\\?") & set(fetch.safe_stem("a[b]c#d^e|f: g/h\\i?"))


# --- main(), with yt-dlp replaced -------------------------------------------

URL = "https://www.youtube.com/watch?v=x"


@pytest.fixture
def vault(tmp_path, monkeypatch):
    """Run fetch.py against an empty vault: vault(*args) returns the files written."""
    meta = {"title": "Ep: One", "uploader": "Show", "upload_date": "20260102",
            "duration": 60, "webpage_url": URL, "subtitles": {"en": [{}]}}
    monkeypatch.setattr(fetch, "find_project_root", lambda: tmp_path)
    monkeypatch.setattr(fetch, "require_yt_dlp", lambda: None)
    monkeypatch.setattr(fetch, "get_metadata", lambda *a: meta)
    monkeypatch.setattr(fetch, "fetch_captions", lambda *a: VTT)

    def run(*args):
        monkeypatch.setattr(sys, "argv", ["fetch.py", URL, *args])
        fetch.main()
        return sorted(p.relative_to(tmp_path).as_posix() for p in tmp_path.rglob("*.md"))

    run.root = tmp_path
    return run


def test_default_folder(vault):
    (vault.root / "raw").mkdir()
    assert vault() == ["raw/podcasts/2026-01-02 Show - Ep - One.md"]


def test_out_dir_relative_and_absolute(vault, tmp_path_factory):
    assert vault("--out-dir", "a/b") == ["a/b/2026-01-02 Show - Ep - One.md"]
    elsewhere = tmp_path_factory.mktemp("elsewhere")
    vault("--out-dir", str(elsewhere))
    assert (elsewhere / "2026-01-02 Show - Ep - One.md").is_file()


def test_vault_without_raw_asks_for_a_folder(vault):
    with pytest.raises(SystemExit, match="--out-dir"):
        vault()
    assert not (vault.root / "raw").exists()


def test_existing_file_needs_force(vault):
    out = vault.root / "t" / "2026-01-02 Show - Ep - One.md"
    vault("--out-dir", "t")
    out.write_text("my ==highlight==", encoding="utf-8")
    with pytest.raises(SystemExit, match="already exists"):
        vault("--out-dir", "t")
    assert out.read_text(encoding="utf-8") == "my ==highlight=="
    vault("--out-dir", "t", "--force")
    assert "general kenobi" in out.read_text(encoding="utf-8")


def test_clip_names(vault):
    assert vault("--out-dir", "t", "--clip", "0:03-0:05") == [
        "t/2026-01-02 Show - Ep - One (clip - 0.03-0.05).md"]
    long_topic = "a very long topic " * 8
    names = vault("--out-dir", "u", "--clip", "0:03-0:05", "--topic", long_topic)
    assert names[-1].endswith(").md")


def test_topic_without_clip_is_refused(vault):
    with pytest.raises(SystemExit):
        vault("--topic", "x")
