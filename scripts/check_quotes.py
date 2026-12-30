#!/usr/bin/env python3
"""Check that quoted evidence is really in the source it cites.

    python3 scripts/check_quotes.py [page ...]     # default: every wiki page

Compares words only: case, punctuation, line wraps, markdown links and transcript
timestamps are ignored, and an ellipsis or a [bracketed] edit splits a quote into
parts that must each appear. PDFs are read with `pdftotext` (poppler).

A quote passes if it is in any raw file the page cites, by raw wikilink or by
`[[sources#key]]`. Exit 1 if a claim-first page (one with a `**Short answer.**`)
has a miss; older pages are reported only. This shows a quote is real, not that
the claim follows from it: that takes a reader.
"""

import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\[\[([^\]|#]+)")
KEY_RE = re.compile(r"\[\[sources#([^\]|]+)")
MIN_WORDS = 3


def norm(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"\[\d+:\d+(:\d+)?\]", " ", text)      # transcript anchors
    text = re.sub(r"\]\([^)]*\)", "", text)               # markdown link targets
    text = re.sub(r"(\w)-\n\s*(\w)", r"\1 \2", text)      # PDF line-end hyphens
    text = re.sub(r"(\w)['’](\w)", r"\1\2", text.lower())
    return " ".join(re.sub(r"[^a-z0-9%$]+", " ", text).split())


def load_raw(root: Path) -> dict[str, str]:
    raw = {}
    for p in sorted((root / "raw").rglob("*")):
        if p.suffix == ".md":
            raw[p.stem] = norm(p.read_text(encoding="utf-8"))
        elif p.suffix == ".pdf":
            try:
                out = subprocess.run(["pdftotext", str(p), "-"], capture_output=True, text=True, check=True)
                raw[p.stem] = norm(out.stdout)
            except (OSError, subprocess.CalledProcessError):
                print(f"warning: cannot read {p.name} (is pdftotext installed?)", file=sys.stderr)
    return raw


def source_keys(root: Path) -> dict[str, str]:
    """`## key` headings in wiki/sources.md -> the raw file each entry links first."""
    path = root / "wiki" / "sources.md"
    keys = {}
    if path.exists():
        for block in re.split(r"(?m)^## ", path.read_text(encoding="utf-8"))[1:]:
            link = LINK_RE.search(block)
            if link:
                keys[block.split("\n", 1)[0].strip()] = link.group(1)
    return keys


def quotes(text: str) -> list[str]:
    """Double-quoted spans, paired within one paragraph or bullet."""
    text = text.split("\n---\n", 1)[-1] if text.startswith("---") else text
    text = re.sub(r"(?s)```.*?```", " ", text)
    text = re.sub(r"(?m)^> ?", "", text)
    out = []
    for block in re.split(r"\n\s*\n|\n(?=\s*[-*] |#|\|)", text):
        out += re.findall(r'"([^"]+)"', " ".join(block.split()))
    return out


def parts(quote: str) -> list[str]:
    found = (norm(x) for x in re.split(r"…|\.\.\.|\[[^\]]*\]", quote))
    return [x for x in found if len(x.split()) >= MIN_WORDS]


def check(page: Path, raw: dict[str, str], keys: dict[str, str]) -> tuple[int, list[str]]:
    text = page.read_text(encoding="utf-8")
    cited = {*LINK_RE.findall(text), *(keys[k] for k in KEY_RE.findall(text) if k in keys)}
    pool = [f" {raw[c]} " for c in cited if c in raw]
    total, misses = 0, []
    for q in quotes(text):
        ps = parts(q)
        if ps:
            total += 1
            if not all(any(f" {p} " in r for r in pool) for p in ps):
                misses.append(q)
    unknown = [f"unknown source key: {k}" for k in KEY_RE.findall(text) if k not in keys]
    return total, misses + unknown


def main() -> int:
    raw, keys = load_raw(ROOT), source_keys(ROOT)
    pages = [Path(a) for a in sys.argv[1:]] or [
        p for p in sorted((ROOT / "wiki").rglob("*.md")) if p.name not in {"index.md", "log.md"}]
    total = missed = 0
    failed = False
    for page in pages:
        n, misses = check(page, raw, keys)
        total, missed = total + n, missed + len(misses)
        strict = "**Short answer.**" in page.read_text(encoding="utf-8")
        for m in misses:
            print(f"{'ERROR' if strict else 'old  '} {page.stem}: {m[:150]}")
        failed |= strict and bool(misses)
    print(f"quotes: {total} checked, {total - missed} found, {missed} not found")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
