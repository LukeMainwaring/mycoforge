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
- [[Verification Bottleneck]] — start here on review and checking: the constraint moves from writing code to judging it; producing got cheap, reviewing did not, and slop compounds; the founder's version; links the three pages below
- [[Verification Layer]] — what to build so agents can ship: invariants, evals, deterministic gates, review agents; a separate checker, on finished work; the enterprise version
- [[Review at Volume]] — keeping up when PRs keep doubling: Spawn's checks after merge, Anthropic's outcome-tuned review and revert rate, metrics for the bottleneck
- [[Repeated Attempts and Checkers]] — past about 100 attempts, more only pay off where a check can pick the winner; how often test suites are flaky or reject correct answers
- [[Just-in-Time Planning]] — prototypes replace design docs when building is cheap; plan in proportion to expected pain
- [[Everyone Ships]] — non-technical staff ship the 0→1 prototype; the mechanisms that make it systemic
- [[Fix the Principle, Not the Example]] — how a self-improving loop learns from corrections without overfitting; Cainex's back-tested loop
- [[Build for Rebuilding]] — software as disposable per model generation; a rebuild is done when the old path is gone
- [[Prototype, Dogfood, Productionize]] — internal agents that earn it become product; building with AI teaches harness design
- [[AI-Native SDLC]] — six stages as a loop; the committed-artifact chain (intent → spec → plan → diff → PR → incident) as handoff and audit trail
- [[Advisory and Deterministic Controls]] — skills advise, hooks enforce; the layered control model and where each layer runs
- [[Tiered Autonomy]] — autonomy scaled by deviation, environment, change size, and guardrail maturity; stops at the production gate, contested by Spawn and by Anthropic's own two/one/zero human approvals by risk class; METR's time horizon: seven-month doubling at 50%, 4-6x shorter at 80%
- [[Token Efficiency]] — cost per successful task as the unit; routing, plan/execute model split, cost per accepted PR (Warp's $80 → $15–20), benchmarks on your own runs, fine-tuned open models
- [[Progressive Disclosure]] — metadata at the top of knowledge files so agents load only the slice they need; the index is for routing, not reasoning; what WikiSkill's flat call count does and does not show; this KB is one
- [[Skill Evolution]] — agents improving their own skills from traces; WikiSkill's persistent wiki between raw and skills, gated and rolled back; Warp's Skill Doctor, gated by a person; DGM's archive of every variant vs a better-than-best gate
- [[Belief Ledger]] — gbrain's append-only record of what a brain believed and when: diff beliefs not rows, logical identity, two clocks, trust per event, disclosed coverage
- [[Provenance Tags]] — obsidian-wiki's extracted / inferred / ambiguous mark on every claim, with lint for speculative drift; origin vs standing against this KB's callouts; why the lint does not transfer
- [[Unattended Agent State]] — Anthropic's daily-brief pattern: read-only preferences vs read-write state, per-source bookmarks, append-only ledger, verify then confirm then record; what `/scout` has and lacks
- [[Stigmergic Coordination]] — agents coordinate through the code, not messages: Spawn's no-PR, fix-forward, hourly-convergence engineering; the gate moves to irreversibility
- [[Agent Fleets, Not Teammates]] — one host's case that agents organize as an orchestrator plus disposable sub-agents over shared context, not a roster of named teammates; low confidence
- [[Harness Calibration]] — harness structure that patched an older model over-constrains the next: redundant checks, fixed steps, narrow tools, forced delegation, undersized budgets; what stays (hard limits, approvals, final checks); toy-benchmark costs, with accuracy reported for only some
- [[Agent Readiness]] — Factory's repository scorecard: eight pillars of yes/no signals, five levels, Level 3 as the floor for unattended agents, share of repos at Level 3+ as the headline number; one vendor, low confidence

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

- [[Why LLM Wikis Beat RAG]] — compile-at-ingest vs retrieve-at-query, claims marked

## Raw sources

- [[2026-04-04 LLM Wiki (Karpathy)]] — the founding gist (article, 2026-04-04)
- [[2026-04-24 Y Combinator - How To Build A Company With AI From The Ground Up]] — Diana Hu talk (podcast, 2026-04-24)
- [[2026-05-21 Y Combinator - How to Build a Self-Improving Company with AI]] — Tom Blomfield talk (podcast, 2026-05-21)
- [[2026-05-06 The Founders Playbook (Anthropic)]] — Anthropic's AI-native startup lifecycle ebook (article/PDF, 2026-05-06)
- [[2026-06-03 Running an AI-native Engineering Org (Anthropic)]] — Claude Code team's first-party account (article, 2026-06-03)
- [[2026-08-20 The Claude Code Guide For Startups]] — five rules from a dozen Claude Code startups (article/PDF, 2026-08-20)
- [[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]] — Anthropic's enterprise SDLC playbook: plays per stage with governance and metrics (article, 2026-08-21)
- [[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]] — host walks Lieberman's 30 features with commentary (podcast, 2026-09-06)
- [[2026-08-27 WikiSkill - Compiling Agent Experience into Persistent Knowledge for Skill Evolution]] — Google Research paper: a persistent wiki between agent traces and evolved skills (paper, 2026-08-27)
- [[2026-10-15 gbrain Belief Ledger Design (Garry Tan)]] — gbrain design doc for an append-only ledger of belief transitions, with as-built deviations (article, 2026-10-15)
- [[2026-10-22 ar9av obsidian-wiki (repo)]] — skills-first open-source implementation of the Karpathy gist: README, benchmark and repo notes (repo, 2026-10-22)
- [[2026-10-22 langchain-ai openwiki (repo)]] — LangChain's repository-to-wiki tool: scheduled CI ingest opening docs PRs, Grounded Claims pinned to versioned evidence, OKF v0.2 output (repo, 2026-10-22)
- [[2026-10-08 Building Effective Agent Automations (Anthropic)]] — Anthropic's scheduled daily-brief reference implementation on Managed Agents: six rules for unattended agent memory and guardrails (article, 2026-10-08)
- [[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]] — Spawn CEO's account of a ten-person company run by a persistent agent fleet: no PRs, hourly production ships, precedent judges (article, 2026-10-28)
- [[2026-10-31 The AI Daily Brief - How the Most AI Pilled Company in the World Works (clip - Spawn)]] — host retells the Spawn article and adds two doubts and five takeaways; only the commentary is cited (podcast clip, 2026-10-31)
- [[2026-11-03 Latent Space - The 2026 Software Factory Infra Stack - Zach Lloyd]] — Warp's Zach Lloyd on the software factory as infrastructure: factory as code, the stack, scorers, benchmarks, cost per PR (podcast, 2026-11-03)
- [[2026-11-02 Warp - How to build an agentic self improvement loop]] — Warp's DevEx lead on how scorers are built: traces, 0–1 rubrics, failure isolation, a daily self-improvement agent, Skill Doctor (video, 2026-11-02)
- [[2026-11-17 The AI Daily Brief - 7 Things AI-Native Companies Do Differently]] — AI Daily Brief host's round-up of seven practices from companies' published agent accounts, plus his case against agents as teammates; secondhand (podcast, 2026-11-17)
- [[2025-05-29 Darwin Godel Machine - Open-Ended Evolution of Self-Improving Agents]] — Clune lab's self-modifying coding agent: benchmark-tested changes, an archive of every variant, and a measured case of an agent gaming its checker (paper, 2025-05-29)
- [[2024-07-31 Large Language Monkeys - Scaling Inference Compute with Repeated Sampling]] — Stanford paper: coverage keeps rising with more attempts, but picking the right answer needs an automatic check; flaky tests as imperfect verifiers (paper, 2024-07-31)
- [[2025-03-18 Measuring AI Ability to Complete Long Software Tasks]] — METR: the 50% task-completion time horizon, doubling about every seven months since 2019; 80% horizons 4-6x shorter (paper, 2025-03-18, revised 2026-07-10)
- [[2026-11-23 AI Engineer - 12 Rules for a Software Factory That Doesn't Ship Slop]] — Dex Horthy's AI Engineer talk: factories as the old pipeline with an agent at the build step, forward and back pressure, codebase erosion (SlopCodeBench, secondhand), the anti-slop manifesto (podcast, 2026-11-23)
- [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] — Lance Martin on harness anti-patterns for current models: verification rituals, per-step review, fixed process, narrow tools, forced delegation, hidden or undersized budgets, boosters; toy-benchmark costs (article, 2026-12-08)
- [[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]] — Mohamed Hegazy on how Anthropic decides which changes need a human reviewer: classifiers tuned on outcomes, two/one/zero approvals by risk, a daily outer loop; vendor self-report (article, 2026-12-08)
- [[2026-09-21 Software Factory - An Autonomy Maturity Model for the Enterprise (Factory)]] — Factory's white paper: an autonomy maturity model scoring repositories on eight pillars across five levels; undated vendor marketing, file of 2026-09-21 (article/PDF, 2026-09-21)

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
