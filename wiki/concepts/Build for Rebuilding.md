---
type: concept
created: 2026-09-02
updated: 2026-11-29
sources:
  - "[[2026-08-20 The Claude Code Guide For Startups]]"
  - "[[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]"
  - "[[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]]"
  - "[[2025-03-18 Measuring AI Ability to Complete Long Software Tasks]]"
raw:
  - raw/articles/2026-08-20 The Claude Code Guide For Startups.pdf
  - raw/podcasts/2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today.md
  - raw/articles/2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn).md
  - raw/papers/2025-03-18 Measuring AI Ability to Complete Long Software Tasks.md
related:
  - "[[Company Brain]]"
  - "[[Just-in-Time Planning]]"
  - "[[AI Software Factory]]"
  - "[[Self-Improving AI Loop]]"
  - "[[AI-Native Company]]"
  - "[[Founder as Orchestrator]]"
  - "[[Tiered Autonomy]]"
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

The shift has a measured rate. METR ([[2025-03-18 Measuring AI Ability to Complete Long Software Tasks|Kwa et al.]]) timed skilled
people on 170 software and research tasks, ran each frontier model since
2019 on the same tasks, and asked how long a task (in human time) each
model finishes half the time.

> [!claim] The length of task a frontier model can finish half the time has doubled about every seven months since 2019
> confidence: medium · status: supported
> evidence: "time horizon has doubled every 207 days with a 95% bootstrapped
> confidence interval 166-240 days"; "GPT-2 has a 50% time horizon of only
> 2 seconds, while o3 has a 110-minute time horizon". The authors are "more
> confident in the slope of the time horizon trend than in the time horizon
> of any particular model" — [[2025-03-18 Measuring AI Ability to Complete Long Software Tasks]], section 3.2 (revision of 2026-07-10).
> One lab's task suite, software and research tasks only, humans timed
> "without task-specific context"; the authors do not rule out a slower
> trend on real engineering work.

This is the clock behind Spawn's "pointless" above.
What the number does not say about reliability is in [[Tiered Autonomy]].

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
