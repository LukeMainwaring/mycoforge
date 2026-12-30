---
type: decision
status: proposed
created: 2026-12-30
updated: 2026-12-30
related:
  - "[[ADR-007 No Stable Claim Identity]]"
  - "[[ADR-010 Lint the Claim Contract]]"
  - "[[ADR-013 Evidence Stays at File Level]]"
  - "[[Progressive Disclosure]]"
tags: [adr, schema, claims]
---

# ADR-018 Claim-First Pages

## Context

The main reader of a wiki is an agent answering a question, often from another repo. Pages were shaped for a person reading top to bottom, and each ingest added its paragraph where it fit. Measured on 2026-12-30:

- **Pages grow without limit.** [[Verification Bottleneck]] is about 6,000 tokens. Its eleven claims are spread from line 56 to line 307, and nothing states the answer to its question.
- **The claim labels do not separate anything.** Of 87 claims, 77 are `supported` and 61 are `medium`. A founder describing a product and a controlled experiment can carry the same labels.
- **Quotes drift.** Of 561 quoted passages, 72 (13%) are not in a source the page cites, word for word. Most are light rewordings; some are words this KB coined and put in quote marks. [[ADR-013 Evidence Stays at File Level]] rejected a mechanical check because 73 of 131 quotes missed; comparing words only and reading PDFs properly removes most of that noise.
- **Search misses.** Prose is wrapped at 80 columns, so about one four-word phrase in four is split across two lines and a line search cannot find it.
- **Facts about a source repeat at every citation**: who is speaking, that captions are automatic, that it is a vendor.

## Decision (proposed)

One page answers one topic's questions, in this order. [[Verification Bottleneck]], [[Agent Readiness]] and [[Why LLM Wikis Beat RAG]] are converted as examples.

1. **Frontmatter**: `type`, `created`, `updated`, `summary` (the index line, word for word) and `answers` (two to five questions as a user would ask them). `sources`, `raw`, `related` and page-level `confidence` go: the body carries them.
2. **Short answer**: a few sentences that stand alone, including how far to trust them.
3. **Claims**: each a `###` heading stating the claim, then a `basis:` line, then bullets. An evidence bullet cites a source key and quotes it. `Limits:` and `Against:` are bullets of their own. `rg '^### ' wiki` lists every claim.
4. **Reference** sections for tables, steps and definitions nobody disputes.
5. **Not known**: what a user might ask that the sources do not settle.
6. **Go to**: each link says what is there.

`basis` replaces `confidence` and `supported`:

| basis | means |
|---|---|
| `measured` | data with a method, by someone who did not sell the result |
| `self-reported` | a party's numbers or experience of itself |
| `secondhand` | someone reporting another party's work |
| `argued` | reasoning or assertion without data |
| `ours` | this KB's own inference, with what would confirm or refute it |

A claim takes the strongest basis that directly supports it. Add `· contested` or `· superseded` when that is so; the ordinary case is unmarked.

Also:

- **`wiki/sources.md`** holds one entry per raw file: key, who is speaking, weight, what to watch for. Pages cite `[[sources#key]]`. It is not a summary of the source.
- **One home per claim.** Other pages link to it. An ingest edits the claim it bears on instead of adding a paragraph to every page it touches.
- **Size.** Past about 2,500 tokens, split by question.
- **One line per paragraph**, no hard wraps.
- **`scripts/check_quotes.py`** fails a converted page whose quote is not in a source it cites. It proves the quote, not that the claim follows; that needs a reader who did not write the page.
- **A person page** only where people ask about the person. Otherwise the source entry says who is speaking.

## Consequences

- The three examples went from about 9,000 tokens to about 4,100, and `index.md` from about 3,700 to 2,500. Some supporting detail was cut and lives only in `raw/`; the diff shows which.
- `check_claims` in lint reads `[!claim]` callouts and ignores the new form. It needs a new check for `basis`, and `index.md` should be generated from `summary`. Neither is built.
- `sources.md` is linked from everywhere, so link-graph tools must skip it as they skip `index.md`.
- Supersedes [[ADR-010 Lint the Claim Contract]] and the no-check part of [[ADR-013 Evidence Stays at File Level]]. The quote stays the locator, as ADR-013 has it.

## Alternatives

- **Keep the format and add a short answer to each page**: the cheapest useful step, and the fallback. It leaves labels that say nothing and pages that keep growing.
- **One file per claim**: rejected. An answer would take many reads, and [[ADR-007 No Stable Claim Identity]] still holds: nothing needs claim ids.
- **Timestamps or page numbers on every claim**: rejected. A checked quote finds its own place in any file type.
- **Embeddings**: not needed at this size.
