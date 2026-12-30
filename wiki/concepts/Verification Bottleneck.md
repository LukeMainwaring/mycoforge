---
type: concept
created: 2026-07-23
updated: 2026-12-30
sources:
  - "[[2026-06-03 Running an AI-native Engineering Org (Anthropic)]]"
  - "[[2026-05-06 The Founders Playbook (Anthropic)]]"
  - "[[2026-08-20 The Claude Code Guide For Startups]]"
  - "[[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]]"
  - "[[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]"
  - "[[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]]"
  - "[[2026-11-03 Latent Space - The 2026 Software Factory Infra Stack - Zach Lloyd]]"
  - "[[2026-11-17 The AI Daily Brief - 7 Things AI-Native Companies Do Differently]]"
  - "[[2024-07-31 Large Language Monkeys - Scaling Inference Compute with Repeated Sampling]]"
  - "[[2026-11-23 AI Engineer - 12 Rules for a Software Factory That Doesn't Ship Slop]]"
  - "[[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]]"
  - "[[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]"
raw:
  - raw/articles/2026-06-03 Running an AI-native Engineering Org (Anthropic).md
  - raw/articles/2026-05-06 The Founders Playbook (Anthropic).pdf
  - raw/articles/2026-08-20 The Claude Code Guide For Startups.pdf
  - raw/articles/2026-08-21 The AI-Native SDLC Playbook (Anthropic).md
  - raw/podcasts/2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today.md
  - raw/articles/2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn).md
  - raw/podcasts/2026-11-03 Latent Space - The 2026 Software Factory Infra Stack - Zach Lloyd.md
  - raw/podcasts/2026-11-17 The AI Daily Brief - 7 Things AI-Native Companies Do Differently.md
  - raw/papers/2024-07-31 Large Language Monkeys - Scaling Inference Compute with Repeated Sampling.md
  - raw/podcasts/2026-11-23 AI Engineer - 12 Rules for a Software Factory That Doesn't Ship Slop.md
  - raw/articles/2026-12-08 Unhobbling Agent Harnesses (Anthropic).md
  - raw/articles/2026-12-08 Our PRs Doubled Every 45 Days (Anthropic).md
related:
  - "[[AI Software Factory]]"
  - "[[AI-Native Role Archetypes]]"
  - "[[Just-in-Time Planning]]"
  - "[[Founder as Orchestrator]]"
  - "[[Fix the Principle, Not the Example]]"
  - "[[Build for Rebuilding]]"
  - "[[AI-Native SDLC]]"
  - "[[Advisory and Deterministic Controls]]"
  - "[[Tiered Autonomy]]"
  - "[[Token Efficiency]]"
  - "[[Stigmergic Coordination]]"
  - "[[Zach Lloyd]]"
  - "[[Agent Fleets, Not Teammates]]"
  - "[[Dex Horthy]]"
  - "[[Company Brain]]"
  - "[[Harness Calibration]]"
confidence: medium
tags: [ai-native, software-engineering]
---

# Verification Bottleneck

When agents write the code, the constraint moves downstream.

> [!claim] Agentic coding shifts the engineering bottleneck from writing code to verification, review, and security
> confidence: medium · status: supported
> evidence: "writing code, writing tests, and refactoring rarely slows us down
> anymore. But the bottlenecks didn't go away… Verification, code review, and
> security took their place" — [[2026-06-03 Running an AI-native Engineering Org (Anthropic)]].
> First-party from the Claude Code team. Multi-company corroboration:
> [[2026-08-20 The Claude Code Guide For Startups]] makes "Trust, but verify" its
> Rule 3, "the necessary corollary" to automation — "You can't automate a
> process unless you have a reliable means of monitoring and verifying the
> outcome" — and states that none of the dozen startups "are having agents
> merge to main and hoping for the best." Vendor-collected testimonials.
> Enterprise restatement in [[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]]: the
> bottleneck moves "to the steps to the left and right of the build phase…
> which still run at human speed", per-line review "can't keep up once
> agents write most of the diff", and governance cost rises because
> exceptions still route through weekly committees — see [[AI-Native SDLC]].
> The pile-up measured, December 2026: with PRs "doubling roughly every 45
> days", some Anthropic teams "started stamping changes for each other" in
> Slack channels and others "had weeks of backlog" —
> [[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]].

The team's response is **trust-but-verify review**: Claude handles style,
linting, bug-catching, and tests; humans review only where domain expertise
matters — legal partners for risk tolerance, security experts for trust
boundaries, PMs/designers for product taste. This is the review-side complement
of the [[AI Software Factory]]: humans judge output rather than produce it.

> [!claim] The human/AI review boundary is unstable and must be recalibrated per model generation
> confidence: medium · status: supported
> evidence: "the right balance of trust vs. verify will keep changing as the
> models improve. What you need humans for today might look different with the
> next model" — [[2026-06-03 Running an AI-native Engineering Org (Anthropic)]].
> Corroborated by Higgsfield, where each new video/image model "requires new
> skills, evaluations, routing logic, and production testing before
> deployment" and Claude Code "compressed that cycle from days to hours"
> (Alex Mashrabov); the guide's eval advice is explicitly to "prevent drift
> and evaluate future models" — [[2026-08-20 The Claude Code Guide For Startups]].
> Applied to security in the SDLC playbook: a scan "is a point-in-time
> statement about a codebase under a particular model, and both halves go
> stale… each model generation finds vulnerabilities the previous one
> missed", so scans run on a schedule and coverage is dated from the last
> run — [[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]].
> Non-Anthropic corroboration as prescription: [[Alex Lieberman]]'s feature
> 23, "making eval core infrastructure… whenever new models arrive, use a
> standing apparatus to test their cost and performance against the
> company's core processes." The host generalizes: "everyone is now in the
> eval business… you have to basically build in evaluation against some standard
> or else the loops don't work" —
> [[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]].
> The cost half of that apparatus is [[Token Efficiency]].
> Practitioner case for the generation dependence: Spawn's way of working
> stayed flat for two years and only started once a model held up over long
> tasks; each successor fixed most of the last one's issues —
> [[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]].

## What verification is made of

The startup guide is the first source to itemize the verification layer.
Four components recur:

- **Written invariants.** Zingage gave Claude full autonomy early and "it
  shipped plausible code fast. The problem was it drifted from our
  architecture in ways that looked right but weren't." The fix was "567 lines
  of how this team thinks": every invariant, how problems are framed, "how to
  prove something works instead of trusting a confident answer" (Victor Hunt).
  The guide's rule: put what can't change in the root CLAUDE.md — the
  durable-context half of [[Just-in-Time Planning]].
- **Evals and golden sets.** The failure mode is "flying blind": teams get
  far on manual testing and intuition until users report the agent feels
  worse and nobody can separate regressions from noise. Prescription:
  multiple eval sets per key use case, updated regularly. Cainex's back-test
  is the worked example — [[Fix the Principle, Not the Example]].
- **Deterministic gates.** "AI agents are not deterministic, but a lot of
  highly regulated work requires processes to be done the same way every
  time." Hooks fire at fixed lifecycle points "regardless of what the model
  decides" — block a write that fails lint, require a test pass before commit,
  strip secrets. Cainex combines agents with deterministic checks for hospital
  billing.
- **Review agents.** Translucent's reviewer "fans out across a change,
  reviews it from multiple angles, and synthesizes the results"; Heidi runs
  automated reviews against compliance frameworks and routes findings to the
  right human reviewers. Same trust-but-verify split as above: agents do
  breadth, humans do domain judgment.

Artemis Security's framing makes the causal direction explicit: deployment
speed "only works… because we've invested deeply in testing infrastructure,
codebase organization, and team knowledge systems that let agents ship end to
end… structure your codebase, knowledge base, and team the right way, and
every contribution compounds" (Dan Shiebler). Verification infrastructure is
the precondition for speed, not a tax on it — which is also why rebuilding is
cheap for these teams ([[Build for Rebuilding]]: run evals against v1 and v2,
merge the winner).

> [!claim] Verification is a job of its own: findings must be proven, and a different agent or model checks the work
> confidence: medium · status: supported
> evidence: the host's framing is that "the bottleneck across pretty much all
> types of knowledge work has moved from producing the work to verifying it."
> Shopify's security system "treats every finding as a claim that has to be
> proven. If it can't write a test that actually exploits the bug, the
> finding is rejected or downgraded. And the model that checks the finding is
> different from the model that found it." At Runlayer (as heard), a second
> agent reviews each fix adversarially and a QA agent tries to break it in
> production — [[2026-11-17 The AI Daily Brief - 7 Things AI-Native Companies Do Differently]].
> Secondhand through the host. Medium because it agrees with the review
> agents above and the separation of duties in [[Tiered Autonomy]].

Where the second checker sits matters. Anthropic's game-maker harness had an
evaluator agent test the app after each build stage with Opus 4.5 and moved
it to a single check of the finished application with Opus 4.6; on a toy
benchmark a reviewer model on every tool call raised cost per ticket about
89% and "didn’t improve accuracy". The guidance is to "run checks on
finished work against clear completion criteria", send specific failures
back, limit retries, and drop "intermediate quality review steps" —
[[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]]. This narrows the
claim above to finished work and does not contest it; the claim and its
caveats are on [[Harness Calibration]]. Anthropic's Code Review is built the
same way: it skips drafts, and later rounds look at the new changes
"without reopening findings that were already closed"
([[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]).

> [!claim] Calling an AI a teammate lowers the scrutiny its work gets
> confidence: low · status: supported
> evidence: in an HBR study with BCG researchers (May 2026), managers reviewed
> documents with planted errors that were labeled as written by an AI tool, a
> human colleague, or a named "AI team member." They checked the AI
> teammate's work less carefully, and at companies that already treat AI as
> employees scrutiny dropped about 16%. This is as the host reported it; he
> adds "it was one study. It happened very early on" — [[2026-11-17 The AI Daily Brief - 7 Things AI-Native Companies Do Differently]].
> The study itself has not been read. See [[Agent Fleets, Not Teammates]].

## What more attempts buy

Large Language Monkeys ([[2024-07-31 Large Language Monkeys - Scaling Inference Compute with Repeated Sampling|Brown et al. 2024]]) is the first source here
to put numbers on a gap between generating answers and selecting one. The method is the
simplest one available: ask a model the same problem many times, then pick
an answer. The paper splits the result in two. **Coverage** is the share of
problems with a correct answer anywhere in the pile; **precision** is how
often the correct one gets picked.

> [!claim] Past about 100 attempts, more only pay off where a check can pick the winner
> confidence: medium · status: supported
> evidence: on SWE-bench Lite, DeepSeek-Coder-V2-Instruct went "from 15.9%
> with one sample to 56% with 250 samples". On MATH word problems, which
> have no automatic check, coverage rose "from 82.9% with 100 samples to
> 98.44% with 10,000 samples" while majority voting and reward models moved
> "only from 40.50% to 41.41%"; all three selection methods "plateau
> around 100 samples" — [[2024-07-31 Large Language Monkeys - Scaling Inference Compute with Repeated Sampling]], sections 1 and 4.1. The 56% is coverage,
> scored with the benchmark's own tests, which a team fixing a real issue
> would not hold. Five tasks, mid-2024 open models, three simple selection
> methods on two math datasets, each attempt independent with the same
> prompt; the shape of the result is the durable part, not the scores.

Generation was not the limit in the unchecked case: the authors graded 105
reasoning chains behind correct GSM8K answers by hand and found over 90%
of them sound. This is the same shape as the page's opening claim, in a
benchmark setting.

> [!claim] Test suites are imperfect checkers: 11.3% flaky on SWE-bench Lite, and 35 of 122 CodeContests problems reject a reference solution
> confidence: medium · status: supported
> evidence: "11.3% of problems have flaky test suites" on SWE-bench Lite,
> giving inconsistent results on the same candidate; in 30 of those 34
> problems the dataset's own reference fix was flaky too, and some
> generated fixes "pass the tests on some 'lucky' runs and not others". Of
> the 122 CodeContests problems with Python solutions, 35 have official
> correct solutions that fail the tests, so success there "contains an
> element of 'rolling the dice'" — [[2024-07-31 Large Language Monkeys - Scaling Inference Compute with Repeated Sampling]], section 4.2 and Appendix B.2.
> Two benchmarks, and mostly correct answers being failed, not wrong ones
> passed; the paper reports that removing the flaky SWE-bench problems
> leaves its results similar.

## The cost asymmetry

[[Dex Horthy]]'s anti-slop manifesto, read out in
[[2026-11-23 AI Engineer - 12 Rules for a Software Factory That Doesn't Ship Slop]], states
the bottleneck as a price gap and defines slop by it: work is slop "when we
put less effort into producing something than we ask their consumer on the
other end to spend understanding it." Using AI does not make work slop;
passing it on without owning its quality does.

> [!claim] The cost of producing work is approaching zero while the cost of reviewing it stays about constant
> confidence: low · status: supported
> evidence: "the cost of producing a thousand-line PR or a 10-page doc is
> approaching zero, but the cost of reviewing it is still fairly constant";
> a swarm of agents "can produce more work in a single day than a human can
> review in their entire career" — [[2026-11-23 AI Engineer - 12 Rules for a Software Factory That Doesn't Ship Slop]].
> Argued in a manifesto, not measured; auto captions. It is the page's
> opening claim put as a cost, and it applies to documents as much as code.

> [!claim] Slop compounds: the next agent reads and copies what is already in the code and the knowledge base
> confidence: low · status: supported
> evidence: "the more slop sits in our knowledge base, in chat, in code,
> the more of it the next agent reads and copies"; it spreads "when we
> repeatedly work around problems instead of solving them correctly" and
> comes from tools "not biased towards subtracting" — [[2026-11-23 AI Engineer - 12 Rules for a Software Factory That Doesn't Ship Slop]].
> Asserted, no data. Same direction as the stale-context claim in
> [[Company Brain]] and the erosion claim in [[AI Software Factory]].

Horthy's position on where people stay: agent reviewers, linters and
verifiers are "very useful" but "not sufficient"; a person still
reviews some subset, and "what subset, of course, depends on the stakes"
([[Tiered Autonomy]]). People may stop reading most code and review a plan,
a design or a result instead. Unreviewed output is fine where it does not
undermine the outcome, such as prototypes and side projects. This KB's
anti-padding rule is the same defence applied to a wiki: every padded page
is something the next session reads.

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
> own" and approval stays human ([[AI-Native SDLC]]).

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
> good one. This is the playbook's rule of adding every production incident as a
> permanent case, done at scale.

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

## The enterprise version

[[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]] prescribes each of the four for a regulated
enterprise, and adds two more (detail in [[AI-Native SDLC]]):

- **Invariants** become `CLAUDE.md` plus skills with a named policy owner;
  the review pass re-checks the diff against `spec.md` and `plan.md`.
- **Evals** become stage-gate QA: a suite of 20–50 real tasks that runs on
  any change to `CLAUDE.md`, skills, or hooks, "since that configuration
  steers the agent and deserves the regression testing that code gets,"
  with every production incident added as a permanent case.
- **Deterministic gates** are hooks, with the skill/hook split made
  explicit — [[Advisory and Deterministic Controls]].
- **Review agents** run fixed `REVIEW.md` passes on every PR, findings
  ranked by severity, and "findings do not approve or block a PR on their
  own"; branch protection keeps approval human.
- **The feedback loop**: every session verifies its own work (tests, build,
  screenshot diff) before a person sees it, and pastes the literal output,
  so "the evidence comes from the toolchain." Bug fixes start from a
  committed failing test the agent may not edit.
- **A verifier subagent** runs the final check in a fresh context window
  so "the verdict is not colored by the assumptions that produced the code."

The playbook's own measure of the bottleneck is review time per PR, which
"should fall once the tests catch what reviewers used to catch." How far the
agent may go before a human gate is the subject of [[Tiered Autonomy]].

## The founder-level analog

The same displacement recurs one level up in
[[2026-05-06 The Founders Playbook (Anthropic)]]: when building is effortless,
the constraint moves from *writing code* to *choosing and validating what to
build* — "The bottlenecks are no longer what you can build, but what you choose
to build"; the prime directive is "keeping your sense-making ahead of your
building." Same pattern, different altitude: engineers verify agent output,
founders verify the premise (see [[Founder as Orchestrator]] for the failure
modes). Both sources are Anthropic, so this is intra-org corroboration, not
independent replication.

The article's suggested health metrics track this bottleneck: PR cycle time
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
for the guide's "flying blind." His benchmark suite, curated past runs
replayed against a grid of models and harnesses, is a working version of
Lieberman's standing eval apparatus above (detail in [[Token Efficiency]]).
