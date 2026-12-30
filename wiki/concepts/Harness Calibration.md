---
type: concept
summary: Most harness structure patched a weakness in an older model, so the upkeep job is removing it each generation. One vendor article on its own models; the cost figures come from a benchmark its authors call a toy.
answers:
  - Which harness habits now cost more than they return on current models?
  - What structure should stay in a harness as models improve?
  - What happens when an agent is shown a budget too small for its task?
created: 2026-12-10
updated: 2026-12-30
raw:
  - raw/articles/2026-12-08 Unhobbling Agent Harnesses (Anthropic).md
  - raw/articles/2026-12-08 Our PRs Doubled Every 45 Days (Anthropic).md
related:
  - "[[Build for Rebuilding]]"
  - "[[Advisory and Deterministic Controls]]"
  - "[[Verification Bottleneck]]"
  - "[[Agent Fleets, Not Teammates]]"
  - "[[Stigmergic Coordination]]"
  - "[[Token Efficiency]]"
  - "[[Unattended Agent State]]"
  - "[[Lance Martin]]"
  - "[[Tiered Autonomy]]"
tags: [ai-native, agents, harness]
---

# Harness Calibration

## Answer

A harness is the prompts, tools, sub-agents and limits wrapped around a
model. [[Lance Martin]]'s argument: most of that structure was added to patch
a weakness in some earlier model, the right amount moves with each
generation, and the upkeep job is mostly deletion. On current models,
re-check instructions, per-step reviewers, forced delegation and emphasis
words raised cost 11% to 89% with no accuracy gain; narrow tools cap what a
capable model can do; a visible budget that is too small makes the agent
stop early. What stays is the enforced kind: checks on finished work, hard
limits, required approvals, and narrow tools that guard a boundary. It is
one vendor on its own models, and the numbers come from a toy benchmark
with accuracy near its ceiling.

## Claims

> [!claim] Harness structure fitted to one model generation over-constrains the next, and removing it costs nothing measurable
> confidence: medium · status: supported
> basis: the vendor on its own models and harness; the evaluations are not shown, and the later proof run started from parts of the earlier proof, so the two runs are not a clean comparison. Medium because Spawn reports the same thing from outside ([[Build for Rebuilding]]).
> evidence:
> - "turned yesterday’s best practices into today’s anti-patterns" — [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] @ §Patching a gap that Claude no longer has
> - "many fixed rules, with no measurable loss on coding evaluations. The change moved judgment from the prompt to Claude." — [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] @ §Fixed process guidance (Claude Code removed over 80% of its system prompt for the Claude 5 generation)
> - "the team finished faster and used one-third of the output tokens" — [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] @ §Fixed process guidance (a second Fermat's Last Theorem formalization: git and a SQL database in place of a coordination platform, with an early Fable 5.2 choosing how to coordinate)

> [!claim] On current models, re-check instructions, per-step reviewers, forced delegation and emphasis words add cost without adding accuracy
> confidence: low · status: supported
> basis: a support-desk benchmark with Claude Opus 5.5 that the authors call a toy, with the patterns planted by them. Baseline accuracy was near its ceiling, so the test could show cost but not a case where the extra check helps.
> evidence:
> - "without any gain in performance" — [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] @ §Verification rituals (a rule to look an order up again after any refund or escalation: cost up about 23%)
> - "didn’t improve accuracy" — [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] @ §Redundant review steps (a reviewer model on every tool call: cost per ticket up about 89%)
> - "raised cost per ticket by \~55%" — [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] @ §Mis-calibrated sub-agents (a mandate to send fact-finding to a specialist, against offering the same specialist)
> - "raising cost about 11%" — [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] @ §Boosters ("be extra careful on every ticket")
> - "We planted these patterns ourselves, so treat this as illustrative." — [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] @ §Applying this guidance (the matching audit on eight planted patterns cut cost per ticket about 23% while accuracy moved from 99.1% to 99.9%)

> [!claim] A capable model does more with a general tool it understands than with a narrow tool built for one action
> confidence: low · status: supported
> basis: one run, described by the vendor; no comparison against the same team with a messaging tool.
> evidence:
> - "a narrow tool can become a ceiling because its author decides in advance what it can do" — [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] @ §Narrow tools
> - "36,612 writes and 311,734 reads" — [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] @ §Fixed process guidance (a 1,000-agent team over 30 hours on a shared SQL database it was not told how to use; the lead agent set up tables for announcements, assignments, notes, subtasks and finished work)

> [!claim] An agent shown a budget too small for the task stops early, even when nothing enforces the budget
> confidence: low · status: supported
> basis: same toy benchmark, 18 shifts, one model.
> evidence:
> - "Nothing enforced the limit, but as the countdown ran low, Claude stopped and wrote hand-off notes that nothing picked up" — [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] @ §Undersized token budgets
> - "37 of 90 late-shift tickets resolved (41%), against 90 of 90 with the same countdown from 40,000" — [[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] @ §Undersized token budgets (a 6,000-token countdown for a shift of 12 tickets)

## Detail

### The anti-patterns

Three groups, each with the weakness it once patched:

| Structure | Patched | What the source reports now |
|---|---|---|
| Verification rituals ("double-check your work") | calling work done unchecked | a re-lookup rule raised cost about 23%, no gain |
| Reviewer on intermediate steps | drift on long tasks | a reviewer on every tool call raised cost about 89%, no accuracy gain |
| Reasoning scaffolds, think tools | no built-in thinking | unnecessary in most cases since interleaved thinking |
| Fixed steps and rules | not knowing how to do the task | a rule decided in advance can be wrong for the case in front of it |
| Narrow, single-purpose tools | actions that were hard to find | the tool's author has decided in advance what can be done |
| Mandatory delegation, fixed sub-agent roles | weak context management | forced delegation raised cost about 55%; the lead repeated the lookups anyway |
| Hidden or undersized budgets | (limits on output and time) | the agent stops early or misjudges how long it has |
| Boosters (IMPORTANT, MUST) | weak instruction following | "be extra careful" raised cost about 11% |

The example of a fixed rule going wrong is small: the old Claude Code prompt
said to avoid comments by default, which is wrong in a codebase full of
docstrings; its replacement says to match the surrounding code's "comment
density, naming, and idiom". A rule became a principle the model applies to
the case, the same move as [[Fix the Principle, Not the Example]].

A second case from the same company, outside the harness: the first
classifier for which code changes need a human reviewer was "a multi-vector
decision tree" that flagged too many safe changes, and it lost to a
description of the product and its risks handed to a model
([[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]], detail in
[[Tiered Autonomy]]).

### General tools

The source keeps an exception: "Keep narrow tools that enforce a boundary or
that testing shows are useful." What the database run means for coordination
is on [[Stigmergic Coordination]]; the sub-agent findings are on
[[Agent Fleets, Not Teammates]].

### Limits the agent can see

The other half is the limit the agent cannot see: without a clock against a
timeout it "may start work it can’t finish before the timeout, or stop when
it still has time to check its work". The prescription is to show the real
limits and say whether to finish fast or use what is available. Budgets sized
for an older model run short on a newer one because thinking is now always
on ([[Token Efficiency]]).

### What stays

The guidance removes advisory structure and keeps the enforced kind
([[Advisory and Deterministic Controls]]): checks on finished work "against
clear completion criteria", with specific failures sent back and retries
limited; "keep hard limits as backstops"; "keep required approvals"; narrow
tools that enforce a boundary. For process: "Avoid prescribing steps unless
their order or completeness matters," and "For the rules you keep, say when
they apply and why." Effort is set with the effort parameter, not with
wording: "If work looks shallow, try higher effort before adding
instructions."

"Keep required approvals" has a worked case in Anthropic's review policy:
most changes lost their second human reviewer, while billing, user data,
security, login, credentials and compliance paths kept theirs
([[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]).

For unattended runs the source adds one piece of structure: a tool for the
agent to report problems with its task or environment ([[Unattended Agent State]]).

## Limits

- One vendor article about its own models and harness; no independent
  replication is in `raw/`.
- The cost figures are from a benchmark the authors call a toy, with accuracy
  at 99%, so it cannot show a case where an extra check pays.
- The evaluations behind the 80% system-prompt cut are not shown.

## Connections

- [[Build for Rebuilding]]: the same idea applied to the harness, where the
  rebuild is mostly deletion.
- [[Advisory and Deterministic Controls]]: the guidance removes advisory
  structure and keeps the enforced kind.
- [[Fix the Principle, Not the Example]]: a fixed rule replaced by a
  principle the model applies to the case.
- [[Tiered Autonomy]]: Anthropic's review classifier, where a description of
  the product and its risks beat a decision tree.
- [[Stigmergic Coordination]] and [[Agent Fleets, Not Teammates]]: what the
  database run and the sub-agent findings mean for coordination.
- [[Unattended Agent State]]: the one piece of structure the source adds for
  unattended runs.
- [[Token Efficiency]]: budgets sized for an older model run short now that
  thinking is always on.

## For this KB

This KB's harness is `AGENTS.md`, the skills and `kb.toml`. `AGENTS.md`
prescribes numbered steps for Ingest and Lint; by the source's test those
stay only where "order or completeness matters", and several of its rules
state no reason. The source ships audit commands for exactly this
(`/doctor prompt-audit` for `CLAUDE.md` and skills). Recorded as a schema
implication in the ingest's log entry; nothing was changed here.
