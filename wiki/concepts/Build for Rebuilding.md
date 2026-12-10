---
type: concept
created: 2026-09-02
updated: 2026-12-10
sources:
  - "[[2026-08-20 The Claude Code Guide For Startups]]"
  - "[[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]"
  - "[[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]]"
  - "[[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]]"
raw:
  - raw/articles/2026-08-20 The Claude Code Guide For Startups.pdf
  - raw/podcasts/2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today.md
  - raw/articles/2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn).md
  - raw/articles/2026-12-08 Unhobbling Agent Harnesses (Anthropic).md
related:
  - "[[Company Brain]]"
  - "[[Just-in-Time Planning]]"
  - "[[AI Software Factory]]"
  - "[[Self-Improving AI Loop]]"
  - "[[AI-Native Company]]"
  - "[[Founder as Orchestrator]]"
  - "[[Tiered Autonomy]]"
  - "[[Harness Calibration]]"
confidence: medium
tags: [ai-native, software-engineering]
---

# Build for Rebuilding

Rule 4 of [[2026-08-20 The Claude Code Guide For Startups]]: model capability
keeps shifting underneath these teams, so very little is treated as permanent.
Features and scaffolding "were discarded the minute they became sunk costs,"
and the startups count the rebuilding itself as competitive advantage.

> [!claim] AI-native startups treat software as disposable and rebuild it per model generation
> confidence: medium · status: supported
> evidence: Clay: "you build it and then you build it again and then you build
> it again. And then the fourth time you build it, you know everything that's
> needed and you get it right" ([[Kareem Amin]]); Harvey re-architected its
> platform for each wave of model capability: "If we hadn't been willing to say
> 'Hey, we need to scrap this and go agent native' we simply could not have
> these capabilities" (Niko Grupen) —
> [[2026-08-20 The Claude Code Guide For Startups]]. Practitioner corroboration
> of [[Tom Blomfield]]'s ephemeral-software prescription in [[Company Brain]]:
> the durable asset is what you learned across the four builds, not the code.
> Stated as policy by [[Alex Lieberman]] (feature 6): "be willing to throw
> away everything you've built every 3 months and reimagine the workflows
> from first principles." The host softens the cadence and keeps the point:
> "design these new systems for assumptions of change rather than assumptions
> of stasis… not getting attached to the exciting way that you figured out to
> do something just a couple of months ago" —
> [[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]. Consultant
> prescription; first non-Anthropic source for the claim.
> Practitioner case outside the vendor's collection: Spawn's way of working
> stayed flat for two years and only started once a model held up over long
> tasks; each successor fixed most of the last one's issues, and "every model
> that comes out makes the things we added for the last one pointless" —
> [[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]].

One measured rate of capability change is METR's 50% time horizon; see
[[Tiered Autonomy]].

The same rule applies to the harness around the model, where the rebuild is
mostly deletion: for the Claude 5 generation, Claude Code removed over 80% of
its system prompt "with no measurable loss on coding evaluations" —
[[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]]. That is the vendor's
version of Spawn's line above about things added for the last model. See
[[Harness Calibration]].

Commure's completion rule, from Tanay Tandon: "A rebuild isn't done when the
new path ships. It's done when the old path is gone." Teardown "always lost the
prioritization fight" because it ships no features; now an engineer invokes a
skill ("for every feature flag already released to everyone, open a PR removing
it and the associated code"), reviews the fan-out, and migrations that ate dev
cycles are "a plan and a fan out, done in a couple of hours." The same
kill-obsolete-process discipline as [[Just-in-Time Planning]], applied to code
paths.

Tooling the guide attaches: git worktrees so v2 runs beside v1 and evals decide
which one merges ("what makes 'build it four times' cheap"), and plan mode for
any rewrite big enough to drift from the architecture.

## Who does the deleting

Spawn ([[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]])
says the agents do not, yet. In June the CEO looked at six months of work on
a server-run simulation, about 70% of the engine and "one more commit away"
the whole time, and ripped it out; the servers went in July. The models are
"too anchored on what exists today": good at compounding 2% changes, bad at
saying 100,000 lines could be 10,000. He expects them to start deleting on
their own soon; for now it is a human job ([[Founder as Orchestrator]]).
The other half of the rebuild is asked for, not waited on: one engineer
rewrote the renderer in six days, replacing the off-the-shelf graphics
library, for about 25x efficiency.

Lieberman's feature 27 widens the rule from workflows to the business itself:
"maintain a bias towards disrupting the company before someone else does it
for you," which the host reads as reaching "all the way to what work you
should be doing," not just how today's tasks get done
([[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]).

Clay's moat argument follows from this: "the moat for any company right now is
that it needs to be self-improving" — see [[Self-Improving AI Loop]].
