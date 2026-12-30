---
type: decision
status: proposed
created: 2026-12-30
updated: 2026-12-30
related:
  - "[[ADR-013 Evidence Stays at File Level]]"
  - "[[ADR-007 No Stable Claim Identity]]"
  - "[[ADR-010 Lint the Claim Contract]]"
  - "[[Progressive Disclosure]]"
  - "[[Harness Calibration]]"
tags: [adr, schema, claims, provenance]
---

# ADR-018 Answer-First Pages with Located Evidence

A proposal on a branch. Three pages are converted so the format can be read
before it is decided: [[Progressive Disclosure]], [[Harness Calibration]]
and [[Dex Horthy]]. `scripts/check_evidence.py` is a prototype of the one new
check. Nothing else in the repo is changed.

## Context

The schema says "the user reads the wiki (usually in Obsidian)". In practice
the user asks an agent questions and points other projects at the KB over
MCP, and rarely opens a page. The page format was built for the first reader
and is now paying for it with the second. Measured on this instance at
`main` on 2026-12-30:

- **Pages grow by appending.** Each ingest adds a paragraph to an existing
  claim's evidence in arrival order ("First non-practitioner source…", "The
  pile-up measured, December 2026…"). `Verification Bottleneck` is 24 KB and
  five pages are over 17 KB. An agent has to read all of it to find the
  current position, because the current position is written nowhere.
- **The one-line summary lives only in `index.md`**, hand-written and
  appended to like the pages. Entries run to 60 words and the file to 2,071.
  The page itself carries no statement of what it answers.
- **`overview.md` is a second log**: 751 words, mostly one sentence listing
  every source in ingest order.
- **`sources:` and `raw:` say the same thing twice.** On
  `Verification Bottleneck` that is 24 lines of frontmatter before `related:`.
- **Evidence cannot be checked cheaply.** A quote names its file and no place
  in it. A rough script found 129 of 184 quoted spans (70%) verbatim in the
  markdown raw file they appear to cite; the rest are reflowed captions,
  edited quotes, or a quote sitting nearer a different source's link than its
  own. Checking one claim means rereading one source end to end.
- **Page-level `confidence:`** averages claims that carry their own.

What holds up and is kept as is: the three layers, `kb.toml`, the `[!claim]`
callout with its status vocabulary, the append-only log, wikilinks, and
Obsidian compatibility, which costs nothing to keep.

[[ADR-013 Evidence Stays at File Level]] (proposed, never accepted) looked at
locators and declined them, because nothing would check them and a verbatim
check was too noisy across the whole corpus. Two things have changed. The
reader is now an agent that can use a locator to open one passage of a
two-hour transcript. And the check does not need to be corpus-wide or fuzzy:
scoped to the section a locator names, it is exact (19 of 19 on the converted
pages), and every transcript captured by `/transcript` already carries
`[MM:SS]` anchors, so no raw file is touched.

## Decision (proposed)

### 1. Every page has the same skeleton

```markdown
---
type: concept
summary: One or two sentences. The page's answer and how well it is supported.
answers:                 # the questions this page is the right place for
  - How should knowledge files be laid out so agents load only what they need?
created: 2026-09-06
updated: 2026-12-30
raw:                     # one list of repo-relative paths; `sources:` is dropped
  - raw/podcasts/…
related:
  - "[[Token Efficiency]]"
tags: [architecture]
---

# Title

## Answer        the current position in at most about 120 words
## Claims        every contestable statement, as callouts
## Detail        optional; tables, cases and mechanics that are not claims
## Limits        what the sources do not show, and what is not in raw/
## Connections   one link per line, each with the reason to follow it
## For this KB   optional; statements about this KB itself
```

`Answer` is what an agent would say if it read nothing else. It is rewritten
on every ingest that moves the position, and it ends by saying what kind of
evidence it rests on. `summary:` is that answer in one or two sentences.
`answers:` exists for routing: a question is matched against questions, which
works better than matching it against a title.

Person pages use `Who`, `Positions filed here` (links to the pages that hold
the claims) and `Limits`. They carry no claims of their own.

Page-level `confidence:` is dropped. `sources:` is dropped; the wikilinks to
raw files live in the evidence lines, where they do work.

### 2. Evidence is a list, one line per item, each with a place

```markdown
> [!claim] Proposition a later source could contradict
> confidence: medium · status: supported
> basis: who says it, what kind of evidence it is, and the biggest caveat.
> evidence:
> - "verbatim quote" — [[Raw Source]] @ 12:09 (what the quote is about)
> - "verbatim quote" — [[Raw Source]] @ §Heading text
> - "verbatim quote" — [[Raw Source]] @ p.4
```

- The locator is a transcript timestamp, a markdown heading or a PDF page.
  It names an anchor the raw file already has. Nothing is written into `raw/`.
- The quote is short and verbatim. Paraphrase and numbers go in the
  parenthesis after the locator, never inside the quote marks.
- `basis:` holds the reasoning that today is scattered through the evidence
  paragraph: why this confidence and not one higher.
- A corroborating source adds one line. Strongest evidence first, not oldest
  first. The story of how the claim grew belongs to the log.
- The callout keeps its shape, so `scripts/lint.py` passes unchanged on the
  converted pages.

### 3. A size budget, and splitting in place of appending

A page over about 1,500 words is split along its claims at the ingest that
pushes it over: the parent keeps its `Answer` and links to the children.
`Verification Bottleneck` would become a parent and three or four children.

### 4. `index.md` and `overview.md` are derived

`index.md` is generated from each page's `summary:` and never edited by
hand; a lint check fails when the two differ. `overview.md` becomes a short
standing orientation (scope, the clusters, where the evidence is thin) with
no per-source history.

### 5. The query path reads in layers

Index summaries, then `Answer` sections, then claims, then the raw passage at
the locator when a detail matters. The outside studies collected on
2026-12-29 agree that a compiled wiki wins on questions that span sources and
loses detail on single facts, so the format makes the drop to raw one step.
For the MCP server this means `read_page` taking an optional section and
`search_kb` covering `raw/` by default. Not built here.

### 6. One new mechanical check

`scripts/check_evidence.py`: for every located evidence item citing a
markdown raw file, the locator must exist and the quote must appear under it
after normalising whitespace and quote marks. PDF pages are reported as
unchecked. Whether the claim follows from the quote stays in the Lint
judgment pass, as [[ADR-010 Lint the Claim Contract]] has it.

## Consequences

- **Converting a page is checking it.** A locator cannot be written without
  finding the passage, so migration and the source audit are one pass. It
  already paid once: converting [[Progressive Disclosure]] showed its first
  quote had commas the captions do not have.
- An ingest costs slightly more per evidence line and less per page read.
- Answering reads a few hundred words per page in the common case.
- Old-format pages stay valid while migration runs; the check only looks at
  located items, so the two formats can coexist page by page.
- Other instances get the format through `/sync-upstream` plus one migration
  pass each, most active first.
- [[ADR-013 Evidence Stays at File Level]] would be rejected in favour of
  this. [[ADR-007 No Stable Claim Identity]] stands: no claim ids.

## Alternatives

- **Structured data per claim (YAML or JSON beside the page)**: rejected.
  Two files to keep in step, and the agent reads markdown as well as it
  reads YAML.
- **One file per claim**: rejected at this size. It trades one long read for
  many short ones and loses the page's argument.
- **Keep the format, add only a summary field**: the cheapest option and
  half the benefit. It fixes routing and leaves the 24 KB read and the
  uncheckable quotes.
- **Line-range pins, as OpenWiki does**: rejected. Brittle if a raw file is
  ever re-captured, and timestamps and headings are already there.

## Not done in this proposal

- `AGENTS.md`, `scripts/lint.py`, the index generator, the MCP server, the
  ingest and lint skills, and the template's feature markers are untouched.
- Three of 49 wiki pages are converted. No large page has been split.
- The three `index.md` lines for the converted pages still hold the old
  hand-written text.
- PDF page locators are specified and not exercised; no converted page cites
  a PDF.
- No query test compares the two formats on real questions. That is the
  test that should decide this.
