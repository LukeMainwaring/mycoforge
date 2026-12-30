---
type: concept
created: 2026-07-23
updated: 2026-12-30
answers:
  - "What slows a team down once agents write the code?"
  - "Is code review the new bottleneck, and how good is the evidence?"
  - "What should humans still review when AI writes and checks the code?"
  - "Why does AI slop get worse over time?"
  - "What is the founder's version of the verification bottleneck?"
sources:
  - "[[2026-06-03 Running an AI-native Engineering Org (Anthropic)]]"
  - "[[2026-05-06 The Founders Playbook (Anthropic)]]"
  - "[[2026-08-20 The Claude Code Guide For Startups]]"
  - "[[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]]"
  - "[[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]"
  - "[[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]]"
  - "[[2026-11-23 AI Engineer - 12 Rules for a Software Factory That Doesn't Ship Slop]]"
  - "[[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]"
raw:
  - raw/articles/2026-06-03 Running an AI-native Engineering Org (Anthropic).md
  - raw/articles/2026-05-06 The Founders Playbook (Anthropic).pdf
  - raw/articles/2026-08-20 The Claude Code Guide For Startups.pdf
  - raw/articles/2026-08-21 The AI-Native SDLC Playbook (Anthropic).md
  - raw/podcasts/2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today.md
  - raw/articles/2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn).md
  - raw/podcasts/2026-11-23 AI Engineer - 12 Rules for a Software Factory That Doesn't Ship Slop.md
  - raw/articles/2026-12-08 Our PRs Doubled Every 45 Days (Anthropic).md
related:
  - "[[Verification Layer]]"
  - "[[Review at Volume]]"
  - "[[Repeated Attempts and Checkers]]"
  - "[[AI Software Factory]]"
  - "[[AI-Native Role Archetypes]]"
  - "[[Founder as Orchestrator]]"
  - "[[AI-Native SDLC]]"
  - "[[Tiered Autonomy]]"
  - "[[Token Efficiency]]"
  - "[[Dex Horthy]]"
  - "[[Company Brain]]"
confidence: medium
tags: [ai-native, software-engineering]
---

# Verification Bottleneck

**Short answer.** When agents write the code, the constraint moves downstream,
from writing to verification, review and security. Several companies report the
shift and Anthropic has numbers for its own pile-up, but almost all of it is
self-reported by vendors and their customers, so trust the direction more than
any size. The working response is trust but verify: agents check breadth,
people judge where domain expertise or stakes demand it, and that line has to
be redrawn with each model generation.

Three child pages hold the detail:

- [[Verification Layer]]: what to build. Written invariants, evals,
  deterministic gates and review agents; who should check whose work and when;
  the enterprise version.
- [[Review at Volume]]: how Spawn and Anthropic keep up with thousands of
  changes, what happened to their revert rates, and which metrics show the
  bottleneck.
- [[Repeated Attempts and Checkers]]: what generating many attempts buys, and
  how reliable test suites are as the judge.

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
> 23, "making eval core infrastructure": "whenever new models arrive use a
> standing apparatus to test their cost and performance against the
> company's core processes." The host generalizes: "everyone is now in the
> eval business… you have to
> basically build in evaluation against some standard or
> else the loops don't work" — [[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]].
> The cost half of that apparatus is [[Token Efficiency]].
> Practitioner case for the generation dependence: Spawn's way of working
> stayed flat for two years and only started once a model held up over long
> tasks; each successor fixed most of the last one's issues —
> [[2026-10-28 How I Built the Most AI-Pilled Company in the World (Spawn)]].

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

## The founder-level analog

The same displacement recurs one level up in
[[2026-05-06 The Founders Playbook (Anthropic)]]: when building is effortless,
the constraint moves from *writing code* to *choosing and validating what to
build* — "The bottlenecks are no longer what you can build, but what you choose
to build"; the prime directive is keeping "your sense-making ahead of your
building." Same pattern, different altitude: engineers verify agent output,
founders verify the premise (see [[Founder as Orchestrator]] for the failure
modes). Both sources are Anthropic, so this is intra-org corroboration, not
independent replication.

## Not known

- **How large the shift is.** No source here measures engineers' time spent
  writing against reviewing, before and after agents. The one outside study
  mentioned (Harvard, 655 firms) is known only through Anthropic's account of
  it ([[Review at Volume]]).
- **How fast slop compounds, or what it costs.** Horthy asserts it without
  data; the SlopCodeBench paper he draws on is not in `raw/`.
- **Whether reviewing really stays at constant cost.** It is a manifesto's
  claim. No source here prices a review.
