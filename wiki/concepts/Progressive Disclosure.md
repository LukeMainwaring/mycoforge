---
type: concept
summary: Shape knowledge files so an agent can judge relevance from metadata and an index before reading a body. Supported by one practitioner list, one paper's prompt design and one small measurement; nothing ablates it.
answers:
  - How should knowledge files be laid out so agents load only what they need?
  - Why must index and log files stay out of a wiki's link graph?
  - Does index-first reading save tokens, and by how much?
created: 2026-09-06
updated: 2026-12-30
raw:
  - raw/podcasts/2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today.md
  - raw/papers/2026-08-27 WikiSkill - Compiling Agent Experience into Persistent Knowledge for Skill Evolution.md
  - raw/articles/2026-10-22 ar9av obsidian-wiki (repo).md
  - raw/articles/2026-10-22 langchain-ai openwiki (repo).md
related:
  - "[[Token Efficiency]]"
  - "[[Company Brain]]"
  - "[[Skill Evolution]]"
  - "[[Provenance Tags]]"
  - "[[Three-Layer Architecture]]"
  - "[[Why LLM Wikis Beat RAG]]"
  - "[[Organizational Legibility]]"
  - "[[AI-Native SDLC]]"
tags: [ai-native, knowledge-capture, architecture]
---

# Progressive Disclosure

## Answer

Organize knowledge so an agent loads only the slice it needs: relevance
metadata at the top of every file, a one-line-per-page index read first, and
links the agent follows by choice. The index is for routing only. Counted as
a node in the link graph it makes every page two hops from every other, so
bookkeeping files are excluded from graph questions. The one cost figure:
an index-first reader's cost per iteration stayed flat as its trace pile grew,
where three baselines grew linearly. All of it is prescription, prompt design
or small-sample measurement; no source ablates the metadata itself.

## Claims

> [!claim] Knowledge files need machine-readable metadata at the top so an agent can judge relevance without reading the body
> confidence: medium · status: supported
> basis: one practitioner's list read out by a podcast host, plus one paper's prompt. Asserted in both, tested in neither.
> evidence:
> - "use CLI tools to parse metadata in markdown files and traverse dependency relationships allowing agents to be precise about input token usage" — [[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]] @ 11:07 ([[Alex Lieberman]]'s feature 12, read aloud)
> - "making sure that the metadata that an agent can reference to understand whether something is useful is right there at the top of knowledge files that it has access to so that it doesn't waste context window on things it doesn't need" — [[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]] @ 12:09 (the host, who calls it the feature where you "actually do things differently")
> - "PROBLEM + ROOT CAUSE + FIX in one or two sentence" — [[2026-08-27 WikiSkill - Compiling Agent Experience into Persistent Knowledge for Skill Evolution]] @ §E.2 Wiki Maintainer Agent System Prompt (the required shape of each index entry; the skill proposer is given the index, not the wiki)
> - "agents only load relevant content at any given time, which saves context space" — [[2026-08-27 WikiSkill - Compiling Agent Experience into Persistent Knowledge for Skill Evolution]] @ §1 Introduction (progressive disclosure cited as a property of the skill format)

> [!claim] Bookkeeping files must be excluded from the link graph: an index that links every page makes every path two hops long and every centrality score meaningless
> confidence: medium · status: supported
> basis: one repo's own benchmark, ground truth from networkx. n=2 per cell, one 38-page vault, one model (Claude Sonnet); one "with" run failed because the model ignored the CLI.
> evidence:
> - "means nothing. It made the same mistake in both runs" — [[2026-10-22 ar9av obsidian-wiki (repo)]] @ §Does it actually help? (the plain agent routed through `index.md` and named `index` a most-important page; with the CLI 83% correct against 44%, 19s against 81s, same API cost)
> - "`index.md` and `log.md` are reserved documents rather than concepts" — [[2026-10-22 langchain-ai openwiki (repo)]] @ §Open Knowledge Format (OKF v0.2) (a format standard reserves the same two files; OKF is known here only through that README)

> [!claim] Index-first reading makes an optimizer's cost independent of how much raw material exists
> confidence: low · status: supported
> basis: one paper's cost model, at wiki sizes of 4 to 10 pages. A complexity argument with a comparison table, not a measured token bill.
> evidence:
> - "scales linearly with training set size" — [[2026-08-27 WikiSkill - Compiling Agent Experience into Persistent Knowledge for Skill Evolution]] @ §EvoSkill (the baselines; WikiSkill's proposer is one maintainer call plus 10 to 20 ReAct turns per iteration because it reads the index first and opens pages and traces on demand)

## Limits

- No source removes the metadata and measures the difference.
- The WikiSkill evidence is a prompt and a citation, which show intent.
- The obsidian-wiki accuracy figures rest on two runs per cell; the
  wall-clock gap is well outside run-to-run spread, the accuracy gap is not
  established to the same degree.
- The OKF spec itself is not in `raw/`.

## Connections

- [[Token Efficiency]]: this is the token-efficiency mechanism that acts on
  stored knowledge, where routing and model split act on the call.
- [[Company Brain]]: a brain has to be shaped for partial reads, not only
  accumulated.
- [[Organizational Legibility]]: its diarization rule is the same constraint
  applied at capture time.
- [[AI-Native SDLC]]: the under-a-page rule for `CLAUDE.md` is the same
  reasoning from the writing side.
- [[Skill Evolution]]: where the cost model above comes from.
- [[Why LLM Wikis Beat RAG]]: the compile-at-ingest argument that index-first
  routing rests on.

## For this KB

This KB is an instance, and the first source was not describing it. Every
page opens with frontmatter an agent reads before the body, `index.md` is one
line per page and is read first on every query, wikilinks and `related:` are
the graph, and the MCP server's `search_kb` / `read_page` / `get_index` split
is the tools half. `index.md` and `log.md` are never counted as `related:`;
anything that walks wikilinks here, `/connect` above all, should skip them.
