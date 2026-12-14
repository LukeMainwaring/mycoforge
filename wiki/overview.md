---
type: overview
created: 2026-07-10
updated: 2026-12-14
tags: [meta]
---

# Overview

This knowledge base documents **the LLM-wiki pattern itself** — it is the example
content shipped with the MycoForge template, and it eats its own dog food: every
page obeys the schema in `AGENTS.md`, carries provenance, and is indexed and
logged. When you onboard, this content gets replaced by your domain; until then,
it's both the worked example and the documentation.

Start here:

- [[Three-Layer Architecture]] — the raw / wiki / schema split and its ownership rules
- [[Ingest Workflow]] — how knowledge gets in (one source per session)
- [[Subtractive Onboarding]] — the template philosophy: everything on, prune down
- [[Fractal Federation]] — how KBs nest without a special "parent" repo type
- [[Andrej Karpathy]] — author of the source pattern
- [[Why LLM Wikis Beat RAG]] — the synthesis, with its claims marked
- [[AI-Native Company]] — the AI-native cluster: the pattern applied at company
  scale (loops, legibility, company brain, software factories)

Raw sources so far: Karpathy's founding gist
[[2026-04-04 LLM Wiki (Karpathy)]], two YC talks on AI-native companies
(Diana Hu, Tom Blomfield), and the Claude Code team's first-party account
[[2026-06-03 Running an AI-native Engineering Org (Anthropic)]], and two
Anthropic PDFs: the vendor's prescription to founders
([[2026-05-06 The Founders Playbook (Anthropic)]]) and its multi-company case
collection ([[2026-08-20 The Claude Code Guide For Startups]]), plus its
enterprise SDLC playbook ([[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]]),
filed under [[AI-Native SDLC]], and a first non-Anthropic, non-YC source, a
podcast walking [[Alex Lieberman]]'s thirty AI-native features
([[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]), which added
[[Token Efficiency]] and [[Progressive Disclosure]], and the first paper,
Google Research's WikiSkill
([[2026-08-27 WikiSkill - Compiling Agent Experience into Persistent Knowledge for Skill Evolution]]), which added [[Skill Evolution]] and the first controlled evidence
for the compounding claim, and the first non-markdown implementation of a
brain, gbrain's [[Belief Ledger]] design
([[2026-10-15 gbrain Belief Ledger Design (Garry Tan)]]), which asks what a
wiki's log and git do not record, and the first open-source implementation
of the gist itself, obsidian-wiki ([[2026-10-22 ar9av obsidian-wiki (repo)]]),
which added [[Provenance Tags]] and the rule that bookkeeping files stay out
of the link graph, and the vendor-scale comparator, LangChain's OpenWiki
([[2026-10-22 langchain-ai openwiki (repo)]]), whose scheduled CI ingest and
Grounded Claims put the one-source-per-session rule on record as a choice of
gate ([[Ingest Workflow]]), and Anthropic's scheduled daily-brief automation
([[2026-10-08 Building Effective Agent Automations (Anthropic)]]), which added
[[Unattended Agent State]], the memory discipline `/scout` would need on a
timer, and the first operator's own account outside the vendor and VC
sources, Spawn's CEO on a ten-person company run by an agent fleet
([[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]]),
which added [[Stigmergic Coordination]] and contested the production gate in
[[Tiered Autonomy]]. The AI Daily Brief host's commentary on it
([[2026-10-31 The AI Daily Brief - How the Most AI Pilled Company in the World Works (clip - Spawn)]]) adds the doubts. Warp's [[Zach Lloyd]] on Latent Space
([[2026-11-03 Latent Space - The 2026 Software Factory Infra Stack - Zach Lloyd]])
turned [[AI Software Factory]] from a division of labor into infrastructure
a platform team runs, and gave cost per PR its first numbers; Warp's own
video ([[2026-11-02 Warp - How to build an agentic self improvement loop]])
showed how its scorers are built ([[Self-Improving AI Loop]]). The same
AI Daily Brief host's round-up of seven practices from companies' published
accounts ([[2026-11-17 The AI Daily Brief - 7 Things AI-Native Companies Do Differently]]) is secondhand and lightly filed; its
one new idea is [[Agent Fleets, Not Teammates]]. [[Dex Horthy]]'s AI
Engineer talk ([[2026-11-23 AI Engineer - 12 Rules for a Software Factory That Doesn't Ship Slop]])
is the first source here on what unattended agents do to a codebase over
time ([[AI Software Factory]]) and gives planning a rule, expected pain
([[Just-in-Time Planning]]). Anthropic's [[Lance Martin]] on harness
anti-patterns ([[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]])
added [[Harness Calibration]]: structure built for an older model should
come out as models improve. Its account of its own code review
([[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]) put numbers on
review scaled to risk: two, one or no human approvals, set by classifiers
tuned on past incidents and reverts ([[Tiered Autonomy]],
[[Verification Bottleneck]]). Factory's white paper
([[2026-09-21 Software Factory - An Autonomy Maturity Model for the Enterprise (Factory)]])
added [[Agent Readiness]], a vendor's scorecard for whether a repository is
ready for unattended agents, filed low. The catalog
lives in [[index]]; the history in [[log]].
