---
name: transcript
description: Fetch a podcast transcript from a YouTube URL into raw/podcasts/ or a folder you pick (full episode or time-range clip).
argument-hint: "<youtube-url> [--clip MM:SS-MM:SS --topic \"<topic>\"] [--out-dir <folder>]"
disable-model-invocation: true
---

# /transcript

Fetch a podcast transcript from a YouTube URL (or anything yt-dlp supports) and save it as a Markdown file: the full episode, or a clip of one time range.

## Usage

- `/transcript <url>`: full episode
- `/transcript <url> --clip MM:SS-MM:SS --topic "<topic>"`: clip (`HH:MM:SS` works too)
- `/transcript <url> --out-dir "<folder>"`: save somewhere other than `raw/podcasts/`
- `/transcript <url> --show "<name>"`: set the show name when the channel doesn't match (e.g. an upload from a guest's channel)
- `/transcript <url> --lang es`: non-English captions (default `en`)
- `/transcript <url> --cookies-from-browser chrome`: retry after an HTTP 429
- `/transcript <url> --force`: overwrite an existing file

Any YouTube URL form works (`youtu.be`, `&list=`, `&t=`); the file records the canonical `watch?v=` URL.

## Workflow

1. **Settle the folder.** The default is `raw/podcasts/`. If the user named a folder, pass it as `--out-dir`, relative to the vault root. If this vault has no `raw/`, ask which folder, offering one or two guesses from the conversation.
2. **Check yt-dlp** with `which yt-dlp`. If it is missing, tell the user to run `uv tool install "yt-dlp[default]"` (or `brew install yt-dlp`) and stop; installing is theirs to do.
3. **Run the script:** `python3 .agents/skills/transcript/fetch.py <args>`. It handles metadata, captions, cleanup, frontmatter, naming and writing.
4. **Report** the saved path and one line: show · title · duration · caption source, with what that source is good for (below). Relay any warning. Then stop: ingesting is a separate step the user starts.

When the script fails:

- **No captions available:** relay its whisper.cpp hint verbatim. Run whisper only if asked.
- **Already exists:** tell the user. The file may carry their highlights or notes, so pass `--force` only if they ask.
- **Rate-limited (HTTP 429):** relay the message. Wait before retrying, and fetch one episode at a time.
- **Anything else:** show the error and stop. YouTube breaks old yt-dlp releases often, so for an unexplained extraction error suggest `uv tool upgrade yt-dlp`.

## What the script writes

- Full episode: `<YYYY-MM-DD> <Show> - <Episode title>.md`
- Clip: `<YYYY-MM-DD> <Show> - <Episode title> (clip - <topic>).md`, or the time range when there is no topic

Characters that break Obsidian links are removed. The part before the clip suffix is trimmed to about 80 characters; the suffix always survives, so clips of one episode stay distinct.

```yaml
---
title: "<Episode title>"
source: <YouTube URL>
show: "<Channel / show name>"
published: YYYY-MM-DD
retrieved: YYYY-MM-DD            # date the transcript was captured
duration: "H:MM:SS"
captions_source: youtube-manual  # or youtube-auto, youtube-auto-translated
clip: "MM:SS-MM:SS"              # clips only
clip_topic: "<topic>"            # clips only
tags:
  - podcast                      # clips add podcast-clip
---
```

Each paragraph starts with a `[MM:SS]` anchor (`[H:MM:SS]` for episodes of an hour or more), so any passage can be found again or refetched as a clip. Captions with `>>` speaker markers are split into turns; from the second turn on, each starts `— ` before its anchor.

## Caption quality

- `youtube-manual`: a file the show uploaded (regional tracks like `en-US` count). Usually the best text, sometimes with speaker turns. It may still be an uploaded machine transcript, so skim the first paragraph.
- `youtube-auto`: YouTube's own speech recognition. Garbled names and jargon, sometimes speaker turns, never speaker names. Fine to summarize from; check before quoting.
- `youtube-auto-translated`: machine-translated speech recognition from another language. Paraphrase only, never quote.

Files captured before 2026-10-25 always say `youtube-manual` (a label bug); treat their label as unknown.

The `title` comes from YouTube's metadata and is the source to trust for the episode title and guest names. The body carries whatever errors the captions had, even for `youtube-manual`. If `kb.toml` has a `[transcript.glossary]`, it lists misheard words and their corrections; apply it when you quote or ingest, and leave the saved file as captured.

## Out of scope

- Spotify, Apple Podcasts and other DRM sources: find the YouTube cross-post of the same episode.
- Speaker names: use the show's official transcript page, or run WhisperX by hand.
