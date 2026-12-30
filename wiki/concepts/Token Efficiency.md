---
type: concept
created: 2026-09-06
updated: 2026-12-30
sources:
  - "[[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]"
  - "[[2026-08-27 WikiSkill - Compiling Agent Experience into Persistent Knowledge for Skill Evolution]]"
  - "[[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]]"
  - "[[2026-11-03 Latent Space - The 2026 Software Factory Infra Stack - Zach Lloyd]]"
  - "[[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]]"
raw:
  - raw/podcasts/2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today.md
  - raw/papers/2026-08-27 WikiSkill - Compiling Agent Experience into Persistent Knowledge for Skill Evolution.md
  - raw/articles/2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn).md
  - raw/podcasts/2026-11-03 Latent Space - The 2026 Software Factory Infra Stack - Zach Lloyd.md
  - raw/articles/2026-12-08 Unhobbling Agent Harnesses (Anthropic).md
related:
  - "[[Zach Lloyd]]"
  - "[[Skill Evolution]]"
  - "[[AI-Native Company]]"
  - "[[Progressive Disclosure]]"
  - "[[AI Software Factory]]"
  - "[[Verification Bottleneck]]"
  - "[[Just-in-Time Planning]]"
  - "[[Company Brain]]"
  - "[[Harness Calibration]]"
confidence: medium
tags: [ai-native, cost]
---

# Token Efficiency

The cost discipline of an [[AI-Native Company]]: not spending fewer tokens,
but getting more successful work per token. Five of [[Alex Lieberman]]'s
thirty features are versions of it (features 4, 9, 11, 12 and 21 in
[[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]).

> [!claim] Cost per successful task is the unit to optimize, and it is a property of the whole model architecture, not of a router
> confidence: medium · status: supported
> evidence: Lieberman: "using model routing to optimize cost per successful task
> across the business." The host's qualification: routing "is part and parcel
> of an overall model architecture that is designed to be adaptable and
> flexible to different types of tasks… matching task difficulty to model
> capability" — [[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]].
> Consultant prescription plus commentator opinion; no cases.

The mechanisms the source lists:

- **Model routing** — match task difficulty to model capability (feature 4).
- **Plan with heavy models, execute with cheap ones** — divide work into
  planning and execution phases (feature 11); the host expects this to
  "naturally fall out" of a routing architecture. This is a different split
  from [[Just-in-Time Planning]], which is about *when* to plan, not which
  model plans.
- **Load only the slice you need** — [[Progressive Disclosure]] over the
  knowledge base (feature 12).
- **Cost per accepted PR** as a key software metric (feature 9). The host's
  caveat: the metrics of agentic delivery are unsettled, but they will need
  "some sense of completeness as well as cost per completeness" to compare
  model–harness combinations "in a more [apples-to-apples] kind of way." The
  Claude Code team's metrics in [[Verification Bottleneck]] (PR cycle time,
  AI-assisted commits) measure throughput; this adds cost per unit of
  accepted output, the [[AI Software Factory]]'s cost line.
- **Fine-tune open-weight models** for high-volume processes with an RL gym
  and first-party data (feature 21). The host's limit: only for organizations
  that already have the capability; most will lean on the labs' own cost
  measures.
- **Skills, not prompts** — a skills distribution system is there to "improve
  token efficiency by triggering consistent skills throughout the workflow"
  (feature 7; the mechanism lives in [[Company Brain]]).

## Skills as a substitute for scale

[[Skill Evolution]] adds a measured version of the routing argument. In
WikiSkill ([[2026-08-27 WikiSkill - Compiling Agent Experience into Persistent Knowledge for Skill Evolution]]) Qwen-3.5-9B with evolved skills averages 47.4% over five
benchmarks against 39.4% for Qwen-3.6-27B without, and skills transfer
across model families, so an expensive model can do the discovery once and
a cheaper one can execute. The caveat cuts both ways: gains grow with model
size (+12.3, +17.5, +23.9 points for 4B, 9B, 27B), and skills evolved by a
small model can carry workarounds that hurt a large one
([[Fix the Principle, Not the Example]]). The proposer's on-demand reading
also makes the optimizer's cost constant in training-set size, the
[[Progressive Disclosure]] payoff with a number on it.

## Cost per PR, measured

Warp is the first source to put numbers on Lieberman's cost-per-accepted-PR
metric, from its own [[AI Software Factory]]
([[2026-11-03 Latent Space - The 2026 Software Factory Infra Stack - Zach Lloyd]]).

> [!claim] Tuning a factory's model and agent choices cut cost per PR about fourfold without raising the revert rate
> confidence: low · status: supported
> evidence: at the start, about $80 per PR, "because we were using like Opus
> where we shouldn't have", a high-powered model on triage, and too many
> subagents; after tuning with the factory's own scorers and benchmarks,
> "like 20 bucks or 15 bucks"; over the last month throughput up 40% and the
> revert rate flat — [[2026-11-03 Latent Space - The 2026 Software Factory Infra Stack - Zach Lloyd]] ([[Zach Lloyd]]).
> One vendor's self-report from a product demo, with no baseline period or
> control for PR size. Auto captions.

The fixes are the routing and plan/execute mechanisms above, found by
measurement rather than chosen up front. Two instruments did it:

- **Cost slicing** — by person, by automation, and by SDLC stage, to see
  where the money goes.
- **Benchmarks on your own runs** — curate past agent runs (say, all the
  front-end ones), replay them against a grid of models and harnesses, and
  plot cost against correctness on "your company's own real runs" instead
  of public benchmarks. The result feeds a model or harness routing policy
  for that codebase. This is the host's "cost per completeness" comparison
  of model–harness pairs, built. The model scores shown in the demo are left
  out; they date fast.

## Tension with token maxing

The YC talks say "burn tokens, not headcount"
([[2026-05-21 Y Combinator - How to Build a Self-Improving Company with AI]])
and run "an uncomfortably high API bill"
([[2026-04-24 Y Combinator - How To Build A Company With AI From The Ground Up]];
see [[AI-Native Company]]); Lieberman's features push cost per task
down. The two are compatible (spend a lot, waste little) and the sources
are looking at different stages: the YC advice is for startups substituting
tokens for hires, Lieberman's for incumbents running high-volume processes,
where a per-task cost is what gets budgeted. Noted as a reading, not a filed
synthesis.

Spawn is the far end of token maxing: $3.1 million on tokens in a month,
30 times payroll, for a ten-person team —
[[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]].
It does not contradict the unit. The CEO would "love to use a cheaper model",
but in Spawn's account only one model's tasks succeeded at all, so cost per
successful task was set by the denominator. The same compatibility reading
as above, at a larger number; one company's self-report.

## Cost from the harness itself

[[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] prices structure a
newer model no longer needs: on a toy benchmark, a per-step reviewer raised
cost per ticket about 89%, forced delegation about 55%, a re-check rule
about 23% and "be extra careful" about 11%. The source reports no accuracy gain
for the reviewer and the re-check rule, and only cost for the other two. It
also shows the unit failing from the other side: a visible token budget set
too low cut late-shift tickets resolved to 41%, so the saving came out of
the successes. Effort is set with the effort parameter, not with prompt
wording. The claims and their caveats (planted patterns, the authors'
"illustrative") are on [[Harness Calibration]].
