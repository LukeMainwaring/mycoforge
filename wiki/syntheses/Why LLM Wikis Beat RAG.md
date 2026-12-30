---
type: synthesis
created: 2026-07-10
updated: 2026-12-30
summary: compiling knowledge at ingest vs retrieving at query time; the case for it, the scale limit, and how thin the direct evidence is
answers:
  - Should I use an LLM wiki or RAG?
  - Do I need embeddings or a vector database for this?
  - At what size does an index-first wiki stop working?
---

# Why LLM Wikis Beat RAG

**Short answer.** For a personal, curated set of sources, a wiki is a good default: the synthesis is done once and kept, and an agent can find pages from an index with no embeddings at around 100 sources. The case is mostly practitioners' experience. No source here compares a wiki with RAG on the same documents and questions, so "beat" is a judgment, not a result.

## Claims

### Compiling knowledge once beats re-deriving it on every question
basis: argued
- [[sources#karpathy-gist]] "the wiki is a persistent, compounding artifact"
- [[sources#yc-blomfield]] "you cannot pump in 100,000 hours worth of recordings into context window". YC's regenerated user manual is the same pattern at company scale ([[Organizational Legibility]]).
- [[sources#wikiskill]] An agent improving skills averages 63.7% with a persistent wiki and 48.7% without one. Measured, on one model, but the wiki holds patterns from traces, so it supports the mechanism and not the document case ([[Skill Evolution]]).

### An index is enough to find pages at personal scale, without embeddings
basis: self-reported
- [[sources#karpathy-gist]] "This works surprisingly well at moderate scale (~100 sources, ~hundreds of pages)"
- [[sources#obsidian-wiki]] ships with "no embedding model, no vector store", and says "20 pages or 2000, roughly the same cost". The 2,000 is asserted; its benchmark is a 38-page vault.
- [[sources#startup-guide]] Omni, in a product: "We avoided a lot of complexity that would have come from a RAG pipeline"
- [[sources#wikiskill]] "The index.md entries are the MOST IMPORTANT part of the wiki", because they decide whether a page gets read. Its wikis hold 4 to 10 patterns.
- Limits: nobody here reports where it stops working. Embeddings remain the next step if it does.

### The gain is cheap maintenance, not better retrieval
basis: argued
- [[sources#karpathy-gist]] "Humans abandon wikis because the maintenance burden grows faster than the value."
- [[sources#openwiki]] A clean update "skips model work and leaves wiki content untouched"; it spends the model only on what changed.

### A wiki whose upkeep lapses is worse than RAG, because it serves stale prose with confidence
basis: ours
- From the maintenance claim above. [[sources#karpathy-gist]] says abandoned wikis lose value, not that they fall below RAG.
- Would confirm: a stale wiki and RAG compared on the same documents and questions. Would refute: readers who discount an old wiki as readily as a retrieved fragment.

## Not known

- A direct comparison on the same corpus.
- The size at which index-first reading fails.

## Go to

- [[Three-Layer Architecture]]: the structure. [[Ingest Workflow]]: how knowledge gets in.
- [[Progressive Disclosure]]: reading the least that answers the question.
- [[Provenance Tags]]: how other wikis mark what is sourced and what is inferred.
