#!/usr/bin/env python3
"""Prototype for proposed ADR-018: check located evidence against raw/.

An evidence item in a claim callout or in prose has the form

    "quote" — [[Raw Source]] @ <locator>

on one line, where the locator is a transcript timestamp (`12:09`), a markdown heading
(`§Heading text`) or a PDF page (`p.4`). For markdown raw files this script
checks that the locator exists and that the quote appears inside that
section, after normalising whitespace, quote marks and caption timestamps.
PDF pages are reported as unchecked. Stdlib only; reads no configuration.

    python3 scripts/check_evidence.py [page ...]     # default: every wiki page
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ITEM_RE = re.compile(r'[“"]([^“”"]{8,}?)[”"]\s*—\s*\[\[([^\]|#]+)\]\]\s*@\s*(.+)$')
LOCATOR_RE = re.compile(r"p\.\d+|\d+:\d\d(?::\d\d)?")
NOTE_RE = re.compile(r"\s*\([^()]*\)[.,;]?\s*$")
STAMP_RE = re.compile(r"^\[(\d+:\d\d(?::\d\d)?)\]")


def norm(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).lower()
    text = re.sub(r"\[\d+:\d\d(?::\d\d)?\]", " ", text)
    text = re.sub(r"[“”\"‘’'`*_\\]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def sections(path: Path) -> dict[str, str]:
    """Map each locator a markdown raw file offers to the text under it."""
    out: dict[str, list[str]] = {}
    heading = stamp = None
    for line in path.read_text(encoding="utf-8", errors="ignore").split("\n"):
        if line.startswith("#"):
            heading = "§" + norm(line.lstrip("# "))
            out.setdefault(heading, [])
        m = STAMP_RE.match(line)
        if m:
            stamp = m.group(1)
            out.setdefault(stamp, [])
        for key in (heading, stamp):
            if key:
                out[key].append(line)
    return {k: norm(" ".join(v)) for k, v in out.items()}


def main() -> int:
    raw = {p.stem: p for p in (ROOT / "raw").rglob("*") if p.is_file()}
    pages = [Path(a) for a in sys.argv[1:]] or sorted((ROOT / "wiki").rglob("*.md"))
    ok = bad = skipped = 0
    for page in pages:
        items = []
        for line in page.read_text(encoding="utf-8").split("\n"):
            m = ITEM_RE.search(line.lstrip("> "))
            if m:
                items.append(m.groups())
        for quote, source, rest in items:
            rest = rest.strip()
            m = LOCATOR_RE.match(rest)
            # A heading locator runs to the end of the line, less one trailing (note).
            locator = m.group(0) if m else (rest if rest.startswith("§") else "")
            where = f"{page.name}: “{quote[:50]}…” @ {locator}"
            path = raw.get(source.strip())
            if path is None:
                print(f"ERROR {where}: source is not a raw file"); bad += 1; continue
            if path.suffix != ".md" or locator.startswith("p."):
                skipped += 1; continue
            secs = sections(path)
            key = "§" + norm(locator[1:]) if locator.startswith("§") else locator
            if key not in secs and locator.startswith("§"):
                key = "§" + norm(NOTE_RE.sub("", locator)[1:])
            if key not in secs:
                print(f"ERROR {where}: locator not found in {path.name}"); bad += 1
            elif norm(quote) not in secs[key]:
                print(f"ERROR {where}: quote not found under that locator"); bad += 1
            else:
                ok += 1
    print(f"evidence: {ok} located and verbatim, {bad} error(s), {skipped} unchecked (PDF)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
