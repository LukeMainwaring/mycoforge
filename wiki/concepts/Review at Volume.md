---
type: concept
created: 2026-12-30
updated: 2026-12-30
answers:
  - "How do teams review code when PRs keep doubling?"
  - "Does adding an AI code reviewer fix the review backlog?"
  - "Does quality drop when fewer humans review changes?"
  - "Can a team drop PRs and check after merge instead?"
  - "Which metrics show whether verification is the bottleneck?"
sources:
  - "[[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]"
  - "[[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]]"
  - "[[2026-06-03 Running an AI-native Engineering Org (Anthropic)]]"
  - "[[2026-11-03 Latent Space - The 2026 Software Factory Infra Stack - Zach Lloyd]]"
  - "[[2026-08-20 The Claude Code Guide For Startups]]"
  - "[[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]]"
raw:
  - raw/articles/2026-12-08 Our PRs Doubled Every 45 Days (Anthropic).md
  - raw/articles/2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn).md
  - raw/articles/2026-06-03 Running an AI-native Engineering Org (Anthropic).md
  - raw/podcasts/2026-11-03 Latent Space - The 2026 Software Factory Infra Stack - Zach Lloyd.md
  - raw/articles/2026-08-20 The Claude Code Guide For Startups.pdf
  - raw/articles/2026-08-21 The AI-Native SDLC Playbook (Anthropic).md
related:
  - "[[Verification Bottleneck]]"
  - "[[Verification Layer]]"
  - "[[Repeated Attempts and Checkers]]"
  - "[[Tiered Autonomy]]"
  - "[[Stigmergic Coordination]]"
  - "[[Self-Improving AI Loop]]"
  - "[[AI-Native SDLC]]"
  - "[[Token Efficiency]]"
  - "[[Zach Lloyd]]"
confidence: medium
tags: [ai-native, software-engineering]
---

# Review at Volume

**Short answer.** An AI reviewer alone does not clear the backlog while a person
must still approve every change. Two companies got past that: Spawn dropped PRs
and runs its full test suite after merge; Anthropic kept PRs, lets low-risk changes land with one
human or none, and tunes that policy daily on outcomes. Both report low revert
rates, and Anthropic's fell by about two thirds as volume rose more than sevenfold. Those
are self-reported, leave out fix-forwards at least at Anthropic, and come
without incident counts, so they do not prove risk per change fell. It is the
keeping-up half of [[Verification Bottleneck]].

## Verification after merge

Spawn ([[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]])
keeps the shift and moves the checks: no PRs, helper agents that did not
write a change try to break it before it lands, the full suite runs against
the latest code every 15 minutes, and anything broken spawns a fixer agent.
Its revert rate is about 0.9% of 123,548 changes over a year, self-reported.
The test fleet (about 5,000 vCPUs and 150 GPUs) shows where the bottleneck
went: verification is still the expensive part, bought with compute rather
than reviewer time. Detail in [[Stigmergic Coordination]].

## Review that keeps up with volume

Anthropic kept the PR and changed who has to approve it (Mohamed Hegazy,
[[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]). The tiers are on
[[Tiered Autonomy]]; this section is what the source says about the
bottleneck itself.

> [!claim] Adding an AI reviewer does not relieve the bottleneck while a person must still approve every change
> confidence: low · status: supported
> evidence: "In my experience, adding an AI reviewer alone is not enough. If
> a person still has to approve every change, people are still the limit."
> The source cites a Harvard study of 655 firms in which coding agents
> raised the number of pull requests "while the time from submission to
> approval went up", with 79% of the firms already using AI code review —
> [[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]. One engineer's
> experience at a vendor that sells the alternative; the study is as the
> source reports it and is not in `raw/`. It cuts against the same vendor's
> playbook, where review findings "do not approve or block a PR on their
> own" and approval stays human ([[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]]; [[AI-Native SDLC]]).

> [!claim] A reviewer can be measured against outcomes (incidents, reverts, blocked releases) where review comments give nothing to measure against
> confidence: low · status: supported
> evidence: review comments "can be subjective. They also tend to not be
> consistent or exhaustive, so it is hard to build an eval on top of them",
> while issues with user impact "usually have a single source of truth". The
> eval set is 12 months of incidents traced to the changes that caused
> them, trending public issues, all reverts, fix-forwards and failed canary
> promotions; "By the end of September, Code Review was catching close to
> 80% of the real incidents in our eval" —
> [[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]. The vendor's own
> eval of its own product, not published. The 80% is how many known-bad
> changes it catches; the source gives no figure for how often it flags a
> good one. This is the playbook's rule that each production incident becomes a
> permanent eval case ([[Verification Layer]]), done at scale.

> [!claim] Anthropic's revert rate fell by about two thirds while merged changes rose more than sevenfold and most stopped needing a second human
> confidence: medium · status: supported
> evidence: merged reverts per 1,000 merged changes, by month in 2026: June
> 4.9 (13,362 changes), July 3.6 (13,098), August 2.5 (30,527), September
> 1.6 (58,235), October 1.6 (100,788) —
> [[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]. Self-reported.
> "Fix-forwards are not counted as reverts", the same limit as Spawn's
> revert rate ([[Stigmergic Coordination]]). The source gives no incident
> counts or change sizes for the period, so the rate alone does not show
> that risk per change fell. It also reports availability gains on two
> APIs and says "a lot of work from a lot of teams went into that"; they
> are not evidence for this claim.

Review also got shorter. The 95th percentile of review rounds per merged PR
went from 11 in early July to a peak of 16 in late August, then to between
6 and 8 from late September; median time from opening a PR to merging fell
from about 9 to 14 hours to 5.7. The reviewer changes behind that: feedback
"on the pattern, instead of on every instance of it", important issues
only, no nits or pre-existing problems, and later rounds limited to new
changes. The other half was the team's: "We changed our coding standards to
be more clear about what we expect to help Claude get it right the first
time."

What holds the arrangement up is a second check after merge. Every day the
team looks at incidents, bugs, reverts, reliability and blocked canaries,
compares them with eval baselines, and updates the classifiers that decide
who reviews what ([[Self-Improving AI Loop]]). Spawn checks after merge in
place of review; Anthropic checks after merge to decide how much review to
keep.

## Measuring the bottleneck

The health metrics suggested in
[[2026-06-03 Running an AI-native Engineering Org (Anthropic)]]
track this bottleneck: PR cycle time
down (and watch for CI/build systems becoming the *next* bottleneck as code
volume grows), onboarding ramp time down, AI-assisted commits up — with the
caveat that throughput is not success; measure the problem you're solving.

Warp's factory metrics
([[2026-11-03 Latent Space - The 2026 Software Factory Infra Stack - Zach Lloyd]])
add one this list lacks: for every merged PR, how many times a human had to
act on it, a direct count of the verification work still left to people.
Anthropic's share of PRs merged with "one human or fewer" is the same count
read as a threshold.
[[Zach Lloyd]] frames the whole apparatus as moving agentic coding out of
"the realm of vibes… and actually into the world of measurement", the cure
for the startup guide's "flying blind" ([[Verification Layer]]). His benchmark suite, curated past runs
replayed against a grid of models and harnesses, is a working version of
Lieberman's standing eval apparatus ([[Verification Bottleneck]]; detail in [[Token Efficiency]]).

## Not known

- **How often Anthropic's reviewer flags a good change.** The source gives the
  share of known incidents caught and no false-alarm rate.
- **Whether incidents fell.** Anthropic gives revert rates and availability,
  not incident counts; Spawn gives a revert rate.
- **What a normal revert rate is.** Neither company gives a figure from before
  agents wrote its code, and no source here gives an industry one.
- **What a review costs.** Spawn lists its test hardware and Warp a total cost
  per PR ([[Token Efficiency]]); nobody splits out verification.
