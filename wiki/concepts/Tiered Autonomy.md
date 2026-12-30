---
type: concept
created: 2026-09-02
updated: 2026-12-30
sources:
  - "[[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]]"
  - "[[2026-08-20 The Claude Code Guide For Startups]]"
  - "[[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]"
  - "[[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]]"
  - "[[2026-11-17 The AI Daily Brief - 7 Things AI-Native Companies Do Differently]]"
  - "[[2025-03-18 Measuring AI Ability to Complete Long Software Tasks]]"
  - "[[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]"
  - "[[2026-09-21 Software Factory - An Autonomy Maturity Model for the Enterprise (Factory)]]"
raw:
  - raw/articles/2026-08-21 The AI-Native SDLC Playbook (Anthropic).md
  - raw/articles/2026-08-20 The Claude Code Guide For Startups.pdf
  - raw/podcasts/2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today.md
  - raw/articles/2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn).md
  - raw/podcasts/2026-11-17 The AI Daily Brief - 7 Things AI-Native Companies Do Differently.md
  - raw/papers/2025-03-18 Measuring AI Ability to Complete Long Software Tasks.md
  - raw/articles/2026-12-08 Our PRs Doubled Every 45 Days (Anthropic).md
  - raw/articles/2026-09-21 Software Factory - An Autonomy Maturity Model for the Enterprise (Factory).pdf
related:
  - "[[AI-Native SDLC]]"
  - "[[Advisory and Deterministic Controls]]"
  - "[[Self-Improving AI Loop]]"
  - "[[Verification Bottleneck]]"
  - "[[Founder as Orchestrator]]"
  - "[[Organizational Legibility]]"
  - "[[Stigmergic Coordination]]"
  - "[[Build for Rebuilding]]"
  - "[[Harness Calibration]]"
  - "[[Agent Readiness]]"
confidence: medium
tags: [ai-native, governance, autonomy]
---

# Tiered Autonomy

How much an agent may do on its own is not a single switch in the
[[AI-Native SDLC]]. It scales along several axes at once, and every axis stops
at the same place: the production gate. One practitioner runs past it and
keeps a gate only at irreversibility ([[Stigmergic Coordination]]). The
vendor whose playbook set that gate now lands its own low-risk changes with
no human review and keeps people on named risk classes.

> [!claim] Agent autonomy is earned by guardrail maturity and bounded by the production gate, never switched on flat
> confidence: medium · status: contested
> evidence: auto-accept "becomes the default for routine work" only "as the
> guardrails from the later plays mature (a tuned CLAUDE.md, skills that
> encode policy, hooks that block unsafe actions, and a test suite Claude can
> run)"; and "the governing principle is that the agent may act up to the
> production gate and cannot pass it" —
> [[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]].
> Practitioner corroboration: none of the dozen startups in
> [[2026-08-20 The Claude Code Guide For Startups]] "are having agents merge
> to main and hoping for the best." Both Anthropic. First non-Anthropic
> corroboration, as prescription: [[Alex Lieberman]]'s feature 29, "autonomy
> must be earned… not given full autonomy right away, but climb a ladder" —
> [[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]].
> Contested by practice: Spawn's agents change live code, ship to production
> hourly with no PRs, and treat an hour without a ship as a SEV-0; the only
> hard gates are "a small set of dumb, hard-coded gates" for actions that
> "can't be undone, like sending a payment" —
> [[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]].
> The ladder half survives (two years of trial before it worked); the
> production-gate half does not, at least for one ten-person company's
> self-report against a vendor playbook and vendor-collected testimonials.
> On this account the gate's place is irreversibility, not production.
> A second departure, from the playbook's own vendor: by early November 2026
> "96% of our changes across our web and desktop, mobile and CLI repos went
> in with one human or fewer, and about a third went in with no human review
> at all, where policy allows"; a person is still required for "billing,
> handling user data, security, logging in, or managing credentials" and for
> compliance paths — [[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]].
> The one human is usually the author. The source does not say who
> authorizes a release, so it contradicts the playbook's human approval on
> every PR directly, and the production gate only as far as the continuous
> deployment it mentions follows a merge. On this account the gate's place
> is risk class. The ladder half is supported again: review went from two
> humans to one to none as the evals and a daily outcome check held.

## The axes

- **By deviation magnitude.** In the closing-the-loop play a deterministic,
  unit-tested detection script (rolling mean and standard deviation, Western
  Electric rules) watches a metric; "detection stays entirely deterministic,
  with no model involved." Response tiers live in version-controlled config:
  at 1σ log only, at 2σ invoke Claude read-only to diagnose, at 3σ Claude may
  act, "though only by opening a PR into the review gate or triggering a
  pre-approved runbook." The tier sets what the agent may do; the band sets
  when it is invoked at all.
- **By environment.** In development the agent deploys freely; staging sits
  in the middle; in production the agent prepares the release and a named
  release manager authorizes it, with a hook enforcing the gate. Deploy,
  status, and rollback are exposed as MCP tools scoped per environment, "so
  the agent's deployment powers are an allowlist rather than a shell script
  with credentials."
- **By change size.** A bounded finding (a scan result, an on-call fix, a
  flaky test) goes straight to a PR through the review gate; anything wider
  is written as `intent.md` and starts again at Plan. The same rule appears in
  the closing-the-loop, recurring-scan, and Claude Tag plays.
- **Over time.** The engineer's stance moves from watching each edit to
  reviewing artifacts after long autonomous sessions, and eventually "to
  building and monitoring loops." Auto mode plus worktrees is what makes
  parallel sessions and the fully autonomous maintenance stage possible.
- **By trust earned.** Lieberman's ladder for any agent, not just a coding
  one: observation, suggestion, acting with approval, acting alone, "until
  they can run whole workflows inside a defined boundary." The host: "we
  don't have to identify everything all at once… an ounce of prevention"
  ([[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]). The same
  rungs as the playbook's guardrail-maturity path, stated as a general policy.
- **By repository readiness.** Factory's white paper counts the guardrails
  per repository: yes/no signals on eight pillars add up to a level, and
  Level 3 is "the minimum bar for production-grade autonomous operation"
  ([[2026-09-21 Software Factory - An Autonomy Maturity Model for the Enterprise (Factory)]],
  detail in [[Agent Readiness]]). It is the playbook's "as the guardrails from
  the later plays mature" given a threshold, by a vendor that shows no data for
  where the threshold sits.

## By risk class, tuned on outcomes

Anthropic's account of its own code review, three months after the playbook
(Mohamed Hegazy, [[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]):
PRs for Claude Code and the Claude apps "were doubling roughly every 45
days", and "any approach that relies on humans looking at everything will
not keep up." The approval rule became a policy, sold as Claude Approvals:
"a deterministic system that runs a certain set of checks on every change
and defines who should approve it." Classifiers put each change in a tier:

- **Two humans** for paths where a mistake costs most or a regulation says
  so: billing, user data, security, login, credentials, compliance.
- **One human** for lower-risk changes whose signals (code review, security
  scan, risk classifiers) are green. Usually that is the person who asked
  Claude for the change; they read it and click merge.
- **None** for lower-risk changes where policy allows, "while still having a
  monitor that goes off whenever our target metrics go off the rails."

> [!claim] Which changes need a human reviewer can be set by classifiers tuned on past outcomes, and most changes then land with one human or none
> confidence: medium · status: supported
> evidence: the weekly share of merged PRs with one human or fewer went from
> 61.9% (week of June 29, 2026) to 95.9% (week of November 2) while PRs
> merged per weekday rose from about 600 to between about 3,800 and 5,100;
> "about a third went in with no human review at all, where policy allows."
> The classifiers were tuned "on historic data, with a set held out", built
> from 12 months of incidents, reverts, fix-forwards, trending public issues
> and blocked canary releases — [[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]].
> A vendor on its own repos, in a post that promotes the product. "One human
> or fewer counts a human author plus anyone who approved the final commit",
> so the one human is usually the author, and the series ends before changes
> began moving to a code host where the tool does not run. The safety
> evidence offered is a revert rate ([[Verification Bottleneck]]); incident
> counts are not given.

What the team reports from getting there, each one team's experience:

- **A description beat a decision tree.** The first classifier weighed risky
  files, a general risk analysis and change size in "a multi-vector decision
  tree"; recall was fine but "we were flagging too many safe changes." What
  worked was describing the product, where its risks are and where fixes
  are expensive, and asking a model whether the change needs a person. The
  same direction as [[Harness Calibration]].
- **A change that cannot be classed low-risk points at the design.** Loading
  most components in the Claude Code CLI's startup path made any exception
  a possible crash on startup, so the path was cut down to the smallest set
  needed to start. That "allowed us to isolate the risk into significantly
  smaller components."
- **Trust lagged the policy.** With zero approvals allowed, "we still saw
  people requesting code reviews, and blocking their own changes until
  someone had reviewed them." Trust came from the daily outcome check, not
  from the tool.
- **One policy for every product did not work.** Across a CLI, a desktop
  app, an API and a backend service a single risk classification "is either
  too strict or too loose." Teams now override a default in nested policy
  files, and changes to any policy or classifier follow one central
  process. Teams have written classifiers for risk, architecture
  invariants, decisions that need a person, and "break glass" during an
  incident.
- **Re-approval follows the change, not the push.** An approval stands
  while later commits "stay within your comments and do not add risk or
  scope."

## How long a task to hand over

The change-size axis routes by scope; none of the axes says how long a
task an agent can be left alone with. METR's time horizon
([[2025-03-18 Measuring AI Ability to Complete Long Software Tasks|Kwa et al.]]) is a measure of that: the length of task, in
skilled-human time, that a model completes at a given success rate. METR
ran frontier models from 2019 to early 2025 on about 170 software and
research tasks, most of them timed on skilled people.

> [!claim] The length of task a frontier model can finish half the time doubled about every seven months from 2019 to early 2025
> confidence: medium · status: supported
> evidence: "time horizon has doubled every 207 days with a 95% bootstrapped
> confidence interval 166-240 days"; "GPT-2 has a 50% time horizon of only
> 2 seconds, while o3 has a 110-minute time horizon". The authors are "more
> confident in the slope of the time horizon trend than in the time horizon
> of any particular model" — [[2025-03-18 Measuring AI Ability to Complete Long Software Tasks]], section 3.2 (revision of 2026-07-10).
> One lab's task suite, software and research tasks only; 148 of 169 tasks
> have human baselines and the rest researcher estimates (section 2.2),
> with humans timed "without task-specific context" (section 1). The
> authors "do not rule out the possibility that trends are meaningfully
> slower" on the work of real software engineering jobs.

> [!claim] At an 80% success rate the task length is 4-6x shorter than the headline 50% horizon
> confidence: medium · status: supported
> evidence: at 80% the doubling time is about the same (204 days against
> 207), but "models' 80% time horizons are 4-6x shorter, suggesting that
> even models that sometimes succeed on difficult and diverse tasks cannot
> reliably perform tasks of moderate length". From reading 63 failed runs
> of two models (GPT-4 1106 and o1), agents "still seem to struggle" in
> "environments without clear feedback loops, or where the agent needs to
> proactively seek out relevant information". Models "perform worse on
> tasks that have higher messiness scores" at the same length, though the
> trend over time is similar there, with "no evidence of plateaus" —
> [[2025-03-18 Measuring AI Ability to Complete Long Software Tasks]], sections 3.2.1, 3.3 and 4. The authors say the dataset is too
> small to measure horizons at very high success rates such as 95%.

The horizon is also measured against people working without context. On
METR's own pull requests, contractors took 5 to 18 times longer than the
repo's maintainers, and agent performance was "consistent with contractor
time-to-complete". Compare the written invariants in
[[Verification Bottleneck]].

## The human sandwich

Lieberman's feature 22 keeps "human touch and judgment at the first and final
mile of most processes." The host agrees "wholeheartedly" with the two ends
and is explicit that the middle is unsolved: "what I'm less sure is where
we'll find the right intervention points are for humans in the middle of
processes… I don't think that we know exactly the right patterns"
([[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]). The
playbook's answer for the SDLC is the gates (ask-hooks at deploy, never in the
build); no source yet gives the general answer. The goal-plus-guardrails
framing of the ladder is also the host's alternative to automating a mapped
human process ([[Organizational Legibility]]).

## Separation of duties

The agent that wrote the code has no route to approve it, and the agent that
proposed a scan fix has no route to merge it. Each non-interactive run acts
under the agent's own identity, "so the pipeline log separates what the agent
did from what the engineer who triggered it did." Anything the agent writes
arrives as a PR behind branch protection. Between autonomous stages sits "an
independent confidence gate… a deterministic check or an adversarial reviewing
agent, deciding whether the previous stage's output continues or is escalated
to a human." The playbook's closing line: "The loop keeps running. Human
judgement stays above it."

Anthropic's own repos no longer require the human approval on every change
(above). The tool it built to carry a PR from approval to merge keeps the
other half of the rule: PR Steward resolves merge conflicts and failing
tests and "is designed not to approve or merge anything itself"
([[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]).

This is the enterprise version of the human/AI review boundary in
[[Verification Bottleneck]], made explicit as tiers rather than recalibrated by
feel, and it is what the policy layer in a [[Self-Improving AI Loop]] looks
like when written down. The enforcement mechanics are in
[[Advisory and Deterministic Controls]]. At founder scale the same shift shows
up as [[Founder as Orchestrator]]: direct less, gate more.

## Review scaled to risk, one owner

A November 2026 AI Daily Brief round-up states the same idea as practice
six: "AI-native companies neither review everything nor do they review
nothing… they always know which human owns the result." Its cases, all
secondhand ([[2026-11-17 The AI Daily Brief - 7 Things AI-Native Companies Do Differently]]), cover the whole range:

- Stripe has a human reviewer on every merge.
- Runlayer (as heard) lets small, low-risk changes merge on their own, and
  humans step in when asked. This is the end of the range that
  [[Stigmergic Coordination]] sits at.
- Ramp sells finance agents, and each customer sets how much they can
  approve alone.
- On every agent-to-agent call, Uber carries a record of the whole chain, so
  a long handoff "traces back to that responsible person"
  ([[Organizational Legibility]]).
- Snap reportedly puts more than half its agent investment into guardrails.

Anthropic is the one firsthand case with numbers: two, one or no human
approvals by risk class (above).

The cases agree that someone has to own the result. They do not agree on where
the review gate sits.
