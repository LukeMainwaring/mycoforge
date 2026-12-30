#!/usr/bin/env python3
"""Fetch a YouTube podcast transcript and save it as Markdown.

Writes to raw/podcasts/ unless --out-dir names another folder. Capture only:
it never ingests into the wiki.

Usage:
    fetch.py <url>
    fetch.py <url> --clip 30:20-31:50 --topic "key argument"
    fetch.py <url> --clip 1:05:30-1:07:00 --topic "methodology"
    fetch.py <url> --show "Acquired"
    fetch.py <url> --out-dir "interviews/transcripts"
    fetch.py <url> --cookies-from-browser chrome   # after an HTTP 429
    fetch.py <url> --force                         # overwrite an existing file

Requires: yt-dlp (`uv tool install "yt-dlp[default]"`, or `brew install yt-dlp`).
Recommends: deno (`brew install deno`), the JS runtime yt-dlp uses for YouTube.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

# --- locating the project ---------------------------------------------------

DEFAULT_OUT_DIR = Path("raw") / "podcasts"


def find_project_root() -> Path:
    """The first folder above this file holding the schema file. AGENTS.md is
    canonical; CLAUDE.md is its symlink, so either one identifies a vault."""
    for ancestor in Path(__file__).resolve().parents:
        if (ancestor / "AGENTS.md").is_file() or (ancestor / "CLAUDE.md").is_file():
            return ancestor
    sys.exit("error: no AGENTS.md or CLAUDE.md found above this script")


def resolve_out_dir(root: Path, out_dir: str | None) -> Path:
    """The folder to write to. A relative --out-dir hangs off the root, an
    absolute one wins the join. The default needs an existing raw/, so a vault
    without that layer never grows one by accident."""
    if out_dir:
        return root / out_dir
    if not (root / "raw").is_dir():
        sys.exit("error: this vault has no raw/ folder; "
                 "pass --out-dir to say where the transcript goes")
    return root / DEFAULT_OUT_DIR


def require_yt_dlp() -> None:
    if shutil.which("yt-dlp") is None:
        sys.exit(
            "error: yt-dlp is not installed.\n"
            '  install with: uv tool install "yt-dlp[default]"\n'
            "  or:           brew install yt-dlp"
        )
    if shutil.which("deno") is None:
        # Captions don't need the JS runtime today; video formats do, and
        # YouTube keeps tightening, so nudge rather than fail.
        print(
            "warning: deno not found; yt-dlp wants a JS runtime for YouTube "
            "(brew install deno). Continuing.",
            file=sys.stderr,
        )


# --- yt-dlp wrappers --------------------------------------------------------

RATE_LIMITED = (
    "YouTube rate-limited this IP (HTTP 429).\n"
    "  wait a few minutes and retry; don't run several fetches in parallel;\n"
    "  or retry with --cookies-from-browser chrome"
)


def run_yt_dlp(args: list[str], what: str) -> subprocess.CompletedProcess:
    res = subprocess.run(["yt-dlp", *args], capture_output=True, text=True)
    if res.returncode != 0:
        if "HTTP Error 429" in res.stderr:
            sys.exit(RATE_LIMITED)
        sys.exit(f"yt-dlp {what} failed:\n{res.stderr.strip()}")
    return res


def get_metadata(url: str, info_path: Path, cookie_args: list[str]) -> dict:
    """Extract video metadata once and save it to info_path, so the caption
    download can reuse it (--load-info-json) instead of hitting YouTube's
    player again. --no-playlist makes a `watch?v=...&list=...` URL mean the
    one video; --flat-playlist keeps a bare playlist URL from extracting
    every entry before we reject it."""
    res = run_yt_dlp(
        ["-J", "--skip-download", "--no-playlist", "--flat-playlist",
         *cookie_args, "--", url],
        "metadata fetch",
    )
    info_path.write_text(res.stdout, encoding="utf-8")
    return json.loads(res.stdout)


def pick_caption_track(meta: dict, lang: str) -> tuple[str, str, str] | None:
    """Choose the caption track to fetch from the metadata's track lists.
    Returns (track key, metadata field, captions_source label), or None.

    Uploader tracks win, regional variants included (`en-US` serves `en`).
    Then YouTube's ASR in the spoken language (`en-orig`), then the plain auto
    key, which is a machine translation when the video was spoken in another
    language (some other `*-orig` key exists)."""
    manual = meta.get("subtitles") or {}
    if lang in manual:
        return lang, "subtitles", "youtube-manual"
    regional = sorted(k for k in manual if k.startswith(f"{lang}-"))
    if regional:
        return regional[0], "subtitles", "youtube-manual"

    auto = meta.get("automatic_captions") or {}
    if f"{lang}-orig" in auto:
        return f"{lang}-orig", "automatic_captions", "youtube-auto"
    if lang in auto:
        spoken_elsewhere = any(k.endswith("-orig") for k in auto)
        label = "youtube-auto-translated" if spoken_elsewhere else "youtube-auto"
        return lang, "automatic_captions", label
    return None


def fetch_captions(
    info_path: Path, track: str, field: str, cookie_args: list[str]
) -> str:
    """Download one caption track as VTT, reusing the saved metadata."""
    out_dir = info_path.parent / "subs"
    write_flag = "--write-subs" if field == "subtitles" else "--write-auto-subs"
    res = run_yt_dlp(
        ["--load-info-json", str(info_path),
         write_flag, "--skip-download",
         "--sub-format", "vtt",
         "--sub-langs", re.escape(track),
         *cookie_args,
         "-o", str(out_dir / "%(id)s.%(ext)s")],
        "caption fetch",
    )
    vtt_files = list(out_dir.glob("*.vtt"))
    if not vtt_files:
        # yt-dlp can log a failed subtitle download and still exit 0.
        if "HTTP Error 429" in res.stderr:
            sys.exit(RATE_LIMITED)
        sys.exit(f"yt-dlp wrote no caption file for track {track!r}:\n"
                 f"{res.stderr.strip()}")
    return vtt_files[0].read_text(encoding="utf-8")


# --- VTT parsing ------------------------------------------------------------

CUE_TIME_RE = re.compile(
    r"^((?:\d+:)?\d{2}:\d{2}\.\d{3})\s+-->\s+((?:\d+:)?\d{2}:\d{2}\.\d{3})"
)
INLINE_TAG_RE = re.compile(r"<[^>]+>")


def vtt_time_to_seconds(s: str) -> float:
    """`HH:MM:SS.mmm`, or `MM:SS.mmm` (the hours are optional in VTT)."""
    *hours, m, sec = s.split(":")
    return int(hours[0] if hours else 0) * 3600 + int(m) * 60 + float(sec)


def parse_vtt(vtt_text: str) -> list[tuple[float, float, list[str]]]:
    """Parse VTT to a list of (start_s, end_s, lines) cues, inline tags stripped.

    Lines within a cue are kept as a list (not pre-joined) so downstream dedup can
    operate at the line level — YouTube auto-captions emit a rolling window where
    each cue contains one or two prior lines plus a new line, and cue-level dedup
    misses that pattern entirely.

    An empty line ends a cue, so anything outside one (the header, notes, styles,
    cue numbers) is ignored. YouTube pads cues with a single space, not an empty
    line, and those stay inside the cue.
    """
    cues: list[tuple[float, float, list[str]]] = []
    cur_start: float | None = None
    cur_end: float | None = None
    cur_lines: list[str] = []

    def flush() -> None:
        nonlocal cur_start, cur_end, cur_lines
        if cur_start is not None and cur_lines:
            cues.append((cur_start, cur_end or cur_start, list(cur_lines)))
        cur_start = cur_end = None
        cur_lines = []

    for line in vtt_text.splitlines():
        m = CUE_TIME_RE.match(line)
        if m:
            flush()
            cur_start = vtt_time_to_seconds(m.group(1))
            cur_end = vtt_time_to_seconds(m.group(2))
            continue
        if not line:
            flush()
            continue
        # Order matters: unescape FIRST so HTML-encoded inline tags like
        # `&lt;c&gt;` become visible `<c>`, then strip them.
        cleaned = INLINE_TAG_RE.sub("", html.unescape(line)).strip()
        if cleaned and cur_start is not None:
            cur_lines.append(cleaned)

    flush()
    return cues


def cues_to_timed_lines(
    cues: list[tuple[float, float, list[str]]],
    window: int = 2,
) -> list[tuple[float, str]]:
    """Flatten cues to (start_s, line) tuples in transcript order, dropping a
    line that repeats one of the last `window` kept lines. That absorbs
    YouTube's rolling-window repetition (each cue re-shows the previous line)
    while keeping a phrase said again later ("Yeah."). The earliest start_s
    wins — that's the cue when the line first appeared, the most accurate
    moment to anchor on."""
    out: list[tuple[float, str]] = []
    for start_s, _, lines in cues:
        for ln in lines:
            if any(ln == prev for _, prev in out[-window:]):
                continue
            out.append((start_s, ln))
    return out


def split_into_turns(
    timed_lines: list[tuple[float, str]],
) -> list[list[tuple[float, str]]]:
    """Split timed lines on `>>` speaker-turn markers (YouTube manual-caption
    convention). Each `>>` boundary opens a new turn; both halves of a `>>`
    that falls mid-line keep the parent cue's start_s. Auto-caption transcripts
    have no `>>` markers and collapse to a single turn (no behavior change)."""
    turns: list[list[tuple[float, str]]] = [[]]
    for start_s, line in timed_lines:
        parts = re.split(r"\s*>>\s*", line)
        for i, part in enumerate(parts):
            part = part.strip()
            if i > 0:
                # `>>` boundary — open a new turn.
                turns.append([])
            if part:
                turns[-1].append((start_s, part))
    return [t for t in turns if t]


# Auto-captions often carry no punctuation at all. Without a cap, the whole
# episode would merge into one "sentence" and one paragraph with one anchor.
MAX_SENTENCE_WORDS = 100


def merge_unterminated(
    timed_sents: list[tuple[float, str]],
) -> list[tuple[float, str]]:
    """Join fragments until one ends with .!?, so a sentence that straddles
    cues reads as one, or until it reaches MAX_SENTENCE_WORDS. Each result keeps
    the start_s of its first fragment (when the speech started)."""
    merged: list[tuple[float, str]] = []
    parts: list[str] = []
    words = 0
    first_s = 0.0
    for start_s, sent in timed_sents:
        if not parts:
            first_s = start_s
        parts.append(sent)
        words += len(sent.split())
        if sent.endswith((".", "!", "?")) or words >= MAX_SENTENCE_WORDS:
            merged.append((first_s, " ".join(parts)))
            parts, words = [], 0
    if parts:
        merged.append((first_s, " ".join(parts)))
    return merged


def select_anchor_format(duration_s: float | None) -> str:
    """Return 'hmmss' for episodes >= 1 hour, else 'mmss'. Fallback 'mmss'
    when duration is unknown."""
    if duration_s and duration_s >= 3600:
        return "hmmss"
    return "mmss"


def fmt_anchor(start_s: float, fmt: str) -> str:
    """Render `[MM:SS]` or `[H:MM:SS]`. Integer seconds (floor)."""
    total = int(start_s)
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    if fmt == "hmmss":
        return f"[{h}:{m:02d}:{s:02d}]"
    return f"[{m}:{s:02d}]"


def lines_to_paragraphs(
    timed_fragments: list[tuple[float, str]],
    target_words: int = 200,
    anchor_fmt: str = "mmss",
) -> str:
    """Sentence-split timed fragments (carrying start_s through), rejoin
    sentences that straddle fragments, then wrap into ~target_words paragraphs. Each paragraph starts with
    `[MM:SS] ` (or `[H:MM:SS] `) using the start_s of its first sentence."""
    timed_sents: list[tuple[float, str]] = []
    for start_s, frag in timed_fragments:
        for sent in re.split(r"(?<=[.!?])\s+", frag):
            sent = sent.strip()
            if sent:
                timed_sents.append((start_s, sent))

    timed_sents = merge_unterminated(timed_sents)

    paragraphs: list[str] = []
    cur_sents: list[str] = []
    cur_words = 0
    cur_anchor: float | None = None
    for start_s, sent in timed_sents:
        if cur_anchor is None:
            cur_anchor = start_s
        cur_sents.append(sent)
        cur_words += len(sent.split())
        if cur_words >= target_words:
            paragraphs.append(
                f"{fmt_anchor(cur_anchor, anchor_fmt)} " + " ".join(cur_sents)
            )
            cur_sents = []
            cur_words = 0
            cur_anchor = None
    if cur_sents:
        paragraphs.append(
            f"{fmt_anchor(cur_anchor or 0.0, anchor_fmt)} " + " ".join(cur_sents)
        )
    return "\n\n".join(paragraphs)


def cues_to_prose(
    cues: list[tuple[float, float, list[str]]],
    anchor_fmt: str = "mmss",
) -> str:
    """Flatten cues to prose. Dedups at the line level (rolling-window absorption),
    splits on `>>` speaker-turn markers, paragraph-wraps each turn with `[MM:SS]`
    anchors at paragraph starts, and prefixes turns 2+ with `— ` (em-dash).
    Auto-caption transcripts (no `>>`) collapse to a single turn — anchors still
    fire."""
    timed = cues_to_timed_lines(cues)
    turns = split_into_turns(timed)
    formatted: list[str] = []
    for i, turn in enumerate(turns):
        wrapped = lines_to_paragraphs(turn, anchor_fmt=anchor_fmt)
        if i > 0:
            wrapped = "— " + wrapped
        formatted.append(wrapped)
    return "\n\n".join(formatted)


# --- clip handling ----------------------------------------------------------

CLIP_RE = re.compile(r"^(\d{1,2}(?::\d{2}){1,2})-(\d{1,2}(?::\d{2}){1,2})$")


def parse_clock(s: str) -> int:
    parts = [int(p) for p in s.split(":")]
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    if len(parts) == 3:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    raise ValueError(f"bad time: {s!r}")


def slice_cues(
    cues: list[tuple[float, float, list[str]]], start_s: float, end_s: float
) -> list[tuple[float, float, list[str]]]:
    """Cues that overlap the range. One that only touches an edge is outside."""
    return [c for c in cues if c[1] > start_s and c[0] < end_s]


# --- filename / formatting --------------------------------------------------

_TRAILING_STOPWORDS = frozenset({
    "a", "an", "and", "the", "of", "in", "on", "at", "to", "for", "with",
    "by", "from", "as", "but", "or", "is", "it",
})


def safe_stem(s: str, max_len: int = 80) -> str:
    """Apply the Obsidian path-breaker rules. Replace `/` and `\\` with `-` (no
    spaces), `:` with ` -` (so "Show: Episode" reads naturally as "Show -
    Episode"), and strip the rest (`#`, `^`, `?`, `|`, `[`, `]`). Truncate at word
    boundaries — and drop trailing stopwords ("on", "the", "and", ...) — so
    titles don't end on a visibly-truncated preposition like "...Journey to"."""
    s = s.replace("/", "-").replace("\\", "-")
    s = s.replace(":", " -")
    s = re.sub(r"[?#^|\[\]]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.rstrip("-").strip()
    if len(s) > max_len:
        cut = s.rfind(" ", 0, max_len + 1)
        # Guard against pathological cases (giant compound word with no space
        # in the first half of the budget) by falling back to the hard cut.
        if cut > max_len // 2:
            s = s[:cut]
        else:
            s = s[:max_len]
        # Drop trailing punctuation and any stopwords left dangling at the end.
        # Stop after one stopword pass so "on the" → "" doesn't strip the whole
        # title; in practice titles end with at most one trailing stopword.
        s = s.rstrip().rstrip("-,").rstrip()
        words = s.split(" ")
        if words and words[-1].lower() in _TRAILING_STOPWORDS:
            s = " ".join(words[:-1]).rstrip().rstrip("-,").rstrip()
    return s


def fmt_duration(seconds: float | None) -> str:
    if not seconds:
        return ""
    total = int(seconds)
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def yaml_dq(s: str) -> str:
    """Escape a string for use as a YAML double-quoted scalar."""
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def describe(
    meta: dict, args: argparse.Namespace, clip_m: re.Match | None, out_dir: Path
) -> tuple[str, str, str, int | float | None, Path]:
    """Title, show, published date, duration and output path from metadata."""
    title = (meta.get("title") or "untitled").strip()
    show = (args.show or meta.get("uploader") or meta.get("channel") or "unknown").strip()
    upload = meta.get("upload_date")  # YYYYMMDD
    if upload and len(upload) == 8 and upload.isdigit():
        published = f"{upload[:4]}-{upload[4:6]}-{upload[6:]}"
    else:
        published = ""
    duration_s = meta.get("duration")

    stem = safe_stem(
        f"{published} {show} - {title}" if published else f"{show} - {title}"
    )
    if clip_m:
        # Truncate the base, never the clip suffix, so clips stay distinct.
        # Without a topic the range names the clip, with `.` for the illegal `:`.
        topic_label = args.topic or args.clip.replace(":", ".")
        stem += f" (clip - {safe_stem(topic_label)})"
    out_path = out_dir / f"{stem}.md"
    return title, show, published, duration_s, out_path


# --- main -------------------------------------------------------------------

def main() -> None:
    ap = argparse.ArgumentParser(
        description="Fetch a YouTube podcast transcript to a Markdown file."
    )
    ap.add_argument("url")
    ap.add_argument("--clip", help="Time range MM:SS-MM:SS or HH:MM:SS-HH:MM:SS")
    ap.add_argument("--topic", help="Topic label for the clip's filename")
    ap.add_argument("--out-dir", metavar="DIR",
                    help="Where to save, relative to the vault root or absolute "
                         "(default: raw/podcasts)")
    ap.add_argument("--lang", default="en", help="Caption language (default: en)")
    ap.add_argument("--show", help="Override the show / channel name")
    ap.add_argument("--cookies-from-browser", metavar="BROWSER",
                    help="Pass browser cookies to yt-dlp (e.g. chrome) after an HTTP 429")
    ap.add_argument("--force", action="store_true",
                    help="Overwrite the output file if it already exists")
    args = ap.parse_args()

    if args.topic and not args.clip:
        ap.error("--topic names a clip; pass --clip too")
    clip_m = None
    if args.clip:
        clip_m = CLIP_RE.match(args.clip)
        if not clip_m:
            sys.exit(
                f"bad --clip format: {args.clip!r} "
                "(expected MM:SS-MM:SS or HH:MM:SS-HH:MM:SS)"
            )
        start_s, end_s = parse_clock(clip_m.group(1)), parse_clock(clip_m.group(2))
        if end_s <= start_s:
            sys.exit(f"--clip end ({clip_m.group(2)}) must be after start ({clip_m.group(1)})")

    require_yt_dlp()
    project_root = find_project_root()
    out_dir = resolve_out_dir(project_root, args.out_dir)
    cookie_args = (["--cookies-from-browser", args.cookies_from_browser]
                   if args.cookies_from_browser else [])

    with tempfile.TemporaryDirectory() as td:
        info_path = Path(td) / "info.json"
        print(f"fetching metadata for {args.url} ...", file=sys.stderr)
        meta = get_metadata(args.url, info_path, cookie_args)
        if meta.get("_type") == "playlist":
            sys.exit("this is a playlist URL; pass a single video URL")

        title, show, published, duration_s, out_path = describe(meta, args, clip_m, out_dir)
        shown = (out_path.relative_to(project_root)
                 if out_path.is_relative_to(project_root) else out_path)
        if out_path.exists() and not args.force:
            sys.exit(
                f"{shown} already exists "
                "(it may carry your ==highlights== or notes); pass --force to overwrite"
            )

        track = pick_caption_track(meta, args.lang)
        if track is None:
            sys.exit(
                f"no {args.lang!r} captions available for this video.\n"
                "fall back to whisper (brew install whisper-cpp):\n"
                f"  yt-dlp -x --audio-format mp3 \"{args.url}\"\n"
                "  whisper-cli -m <ggml-model.bin> -f <audio>.mp3 -otxt"
            )
        key, field, source = track
        print(f"fetching captions ({key}, {source}) ...", file=sys.stderr)
        vtt = fetch_captions(info_path, key, field, cookie_args)

    cues = parse_vtt(vtt)
    if not cues:
        sys.exit("captions file parsed to zero cues; bailing")

    anchor_fmt = select_anchor_format(duration_s)

    if clip_m:
        cues = slice_cues(cues, start_s, end_s)
        if not cues:
            sys.exit(f"no captions found in time range {args.clip}")
    body = cues_to_prose(cues, anchor_fmt=anchor_fmt)
    is_clip = clip_m is not None

    fm: list[str] = ["---"]
    fm.append(f"title: {yaml_dq(title)}")
    # yt-dlp's canonical watch URL, not the pasted one: drops &list=, &t=, &si=.
    fm.append(f"source: {meta.get('webpage_url') or args.url}")
    fm.append(f"show: {yaml_dq(show)}")
    if published:
        fm.append(f"published: {published}")
    fm.append(f"retrieved: {date.today().isoformat()}")
    if duration_s:
        fm.append(f'duration: "{fmt_duration(duration_s)}"')
    fm.append(f"captions_source: {source}")
    if is_clip:
        fm.append(f'clip: "{args.clip}"')
        if args.topic:
            fm.append(f"clip_topic: {yaml_dq(args.topic)}")
    fm.append("tags:")
    fm.append("  - podcast")
    if is_clip:
        fm.append("  - podcast-clip")
    fm.append("---")

    content = "\n".join(fm) + f"\n\n# {title}\n\n{body}\n"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path.write_text(content, encoding="utf-8")

    # Single-line summary on stdout for the calling skill to relay.
    summary_bits = [
        f"saved: {shown}",
        f"show: {show}",
        f"duration: {fmt_duration(duration_s) or 'unknown'}",
        f"captions: {source}",
    ]
    if is_clip:
        summary_bits.append(f"clip: {args.clip}")
    print(" · ".join(summary_bits))


if __name__ == "__main__":
    main()
