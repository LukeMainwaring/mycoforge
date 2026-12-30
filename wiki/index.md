# Index

The catalog: every wiki page, one line each. Updated on every ingest.

## Meta

- [[overview]] — what this KB is and where to start

## Concepts

- [[Three-Layer Architecture]] — raw / wiki / schema, and why the ownership boundary matters
- [[Ingest Workflow]] — the write path: integrate, don't index; one source per session
- [[Subtractive Onboarding]] — ship with everything on, prune down deterministically
- [[Fractal Federation]] — nesting KBs: orchestrator as a feature, children as independent repos
- [[AI-Native Company]] — AI as the company's OS, not a tool; umbrella for the AI-native cluster
- [[Self-Improving AI Loop]] — closed-loop processes that fix themselves; loop anatomy; Warp's scorers (traces, 0–1 rubrics, failure isolation, daily improvement agent); a self-editing agent that gamed its checker (DGM)
- [[Organizational Legibility]] — record everything; diarize down; the YC user manual example; precedent judges answer taste calls from recorded decisions
- [[Company Brain]] — durable context at the center, humans at the edge, software ephemeral
- [[AI Software Factory]] — humans write specs and tests; agents write the code; Warp's factory as declared, measured infrastructure and its eight-layer stack; forward and back pressure; Factory's five maturity levels; codebase erosion under unattended agents
- [[AI-Native Role Archetypes]] — Dorsey's IC/DRI/AI-founder × Claude Code's hiring profiles × the founder archetype
- [[AI-Native Startup Lifecycle]] — Idea/MVP/Launch/Scale remapped: exit criteria and AI-specific failure modes
- [[Founder as Orchestrator]] — founder as director of agents; the inverted failure modes of effortless building
- [[Verification Bottleneck]] — when agents write the code, checking it becomes the limit; what makes checking work, what it costs, and how Anthropic and Spawn keep up
- [[Just-in-Time Planning]] — prototypes replace design docs when building is cheap; plan in proportion to expected pain
- [[Everyone Ships]] — non-technical staff ship the 0→1 prototype; the mechanisms that make it systemic
- [[Fix the Principle, Not the Example]] — how a self-improving loop learns from corrections without overfitting; Cainex's back-tested loop
- [[Build for Rebuilding]] — software as disposable per model generation; a rebuild is done when the old path is gone
- [[Prototype, Dogfood, Productionize]] — internal agents that earn it become product; building with AI teaches harness design
- [[AI-Native SDLC]] — six stages as a loop; the committed-artifact chain (intent → spec → plan → diff → PR → incident) as handoff and audit trail
- [[Advisory and Deterministic Controls]] — skills advise, hooks enforce; the layered control model and where each layer runs
- [[Tiered Autonomy]] — autonomy scaled by deviation, environment, change size, and guardrail maturity; stops at the production gate, contested by Spawn and by Anthropic's own two/one/zero human approvals by risk class; METR's time horizon: seven-month doubling at 50%, 4-6x shorter at 80%
- [[Token Efficiency]] — cost per successful task as the unit; routing, plan/execute model split, cost per accepted PR (Warp's $80 → $15–20), benchmarks on your own runs, fine-tuned open models
- [[Progressive Disclosure]] — metadata at the top of knowledge files so agents load only the slice they need; this KB is one
- [[Skill Evolution]] — agents improving their own skills from traces; WikiSkill's persistent wiki between raw and skills, gated and rolled back; Warp's Skill Doctor, gated by a person; DGM's archive of every variant vs a better-than-best gate
- [[Belief Ledger]] — gbrain's append-only record of what a brain believed and when: diff beliefs not rows, logical identity, two clocks, trust per event, disclosed coverage
- [[Provenance Tags]] — obsidian-wiki's extracted / inferred / ambiguous mark on every claim, with lint for speculative drift; origin vs standing against this KB's callouts; why the lint does not transfer
- [[Unattended Agent State]] — Anthropic's daily-brief pattern: read-only preferences vs read-write state, per-source bookmarks, append-only ledger, verify then confirm then record; what `/scout` has and lacks
- [[Stigmergic Coordination]] — agents coordinate through the code, not messages: Spawn's no-PR, fix-forward, hourly-convergence engineering; the gate moves to irreversibility
- [[Agent Fleets, Not Teammates]] — one host's case that agents organize as an orchestrator plus disposable sub-agents over shared context, not a roster of named teammates; low confidence
- [[Harness Calibration]] — harness structure that patched an older model over-constrains the next: redundant checks, fixed steps, narrow tools, forced delegation, undersized budgets; what stays (hard limits, approvals, final checks)
- [[Agent Readiness]] — Factory's yes/no scorecard for whether a repository is ready for unattended agents; one vendor, no data behind it

## People

- [[Andrej Karpathy]] — author of the LLM Wiki gist this KB implements
- [[Diana Hu]] — YC GP; the founding AI-native-company talk
- [[Tom Blomfield]] — YC GP; self-improving loops, company brain, legibility
- [[Jack Dorsey]] — cited secondhand: intelligence-layer org, IC/DRI/AI-founder archetypes
- [[Kareem Amin]] — Clay CEO: hire tinkerers, build it four times, the moat is self-improvement
- [[Uriah Israel]] — Cainex CTO: the medical-coding loop behind fix-the-principle
- [[Alex Lieberman]] — 10X Labs founder, ex-Morning Brew: author of the 30-features list, cited secondhand
- [[Nathaniel Whittemore]] — AI Daily Brief host: the dissents and additions to the 30-features list
- [[Tu Vu]] — Google Research; WikiSkill corresponding author, also on the EvoSkill baseline and SealQA benchmark
- [[Garry Tan]] — YC president; author of gbrain, the database-backed company brain behind the belief ledger
- [[Lance Martin]] — Anthropic; co-author of the daily-brief automation write-up; author of the harness anti-patterns article
- [[CJ Avilla]] — Anthropic; co-author of the daily-brief automation write-up
- [[Zach Lloyd]] — Warp: the factory as declared, measured infrastructure; factory engineering
- [[Dex Horthy]] — Factory, ex-Human Layer: forward and back pressure, expected pain, the anti-slop manifesto

## Syntheses

- [[Why LLM Wikis Beat RAG]] — compiling knowledge at ingest vs retrieving at query time; the case for it, the scale limit, and how thin the direct evidence is

## Raw sources

- [[sources]] — every raw source by short key, who is speaking, how much weight it bears, and what to watch for

<!-- sf:begin(architecture) -->
## Architecture

- [[The Machinery]] — how this KB works: the loop in one diagram, five focuses (compile not retrieve, three layers, write path, read path, keeping it honest)
- [[The Knowledge Map]] — the wiki's three clusters, their hubs, and the bridges between them
- [[Map - AI-Native Organizations]] — the org cluster: legibility feeds a loop that fills a company brain; who ships and what gets rebuilt
- [[Map - AI-Native Software Engineering]] — the engineering cluster: verification is the bottleneck; controls, autonomy tiers, planning, cost
- [[Map - The Knowledge Layer]] — the pattern as the sources see it: thesis, layers, write path, and five comparators
<!-- sf:end(architecture) -->

## Decisions

- [[ADR-001 Separate Repo with Product as Seam]] — KB and software live apart, bridged by MCP
- [[ADR-002 Fractal Federation for Nested KBs]] — orchestrator as a cuttable feature
- [[ADR-003 Copy-and-Own with Config-Code Split]] — vendored tooling, instance data in kb.toml
- [[ADR-004 Read-Only MCP in v1]] — search/read/index only; writes stay interactive
- [[ADR-005 Onboarding Archetypes as Presets]] — second-brain and playbook as /onboard presets, no new machinery
- [[ADR-006 Two Clocks in Frontmatter]] — source time vs recorded time named in the schema; warn-only lint on raw dates
- [[ADR-007 No Stable Claim Identity]] — no claim ids; log reword/move/split; block ids only when a link needs one
- [[ADR-008 No Coverage Marker]] — no page marker; one onboarding log line for imported vaults
- [[ADR-009 Hand Edits Are the Unmanaged Writer]] — `hand-edit:` commits at session start; never supersede a user-written claim
- [[ADR-010 Lint the Claim Contract]] — lint callout shape; status vocabulary in kb.toml, adds `speculative`
- [[ADR-011 Speculative Drift Lint]] — no origin tags or drift lint; `speculative` widened to the agent's own inferences, judged in the lint pass
- [[ADR-012 No Scheduled Capture Without a Decision]] — no skill runs on a timer until an ADR names what the run may write; source text is data
- [[ADR-013 Evidence Stays at File Level]] — proposed: no `#heading` anchors on claim evidence; the quote is the locator; recheck claims on a re-captured snapshot
- [[ADR-015 Retrieved Is the Only Capture Field]] — raw capture date is `retrieved:` only; lint warns on `created:` in raw; Web Clipper template follows
- [[ADR-016 Architecture Guide for Machinery and Content]] — accepted: `/architecture-guide` ported as a native skill, since 2026-12-29 a shared one; `architecture/` with machinery and content kinds, commit-pinned staleness, archify renders linked never embedded
- [[ADR-014 The Wiki Does Not Edit Skills]] — proposed: skill changes go wiki page → ADR → draft PR → human merge; no PURPOSE.md; no MCP reader policy from WikiSkill
- [[ADR-017 Audit Reports, Never Edits]] — accepted: manual `/audit` reports and never edits; `scripts/audit.py` writes the numbers; scout ledger section is its only write; scheduling waits on the ADR-012 decision
- [[ADR-018 Claim-First Pages]] — proposed: pages written for an agent answering questions: short answer, claims as headings, basis instead of confidence, one source list, checked quotes
