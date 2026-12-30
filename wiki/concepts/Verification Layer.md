---
type: concept
created: 2026-12-30
updated: 2026-12-30
answers:
  - "What do I need in place before letting agents ship code?"
  - "Should a different agent or model check the work?"
  - "Should a reviewer check every step or only the finished result?"
  - "What does verification look like in a regulated enterprise?"
  - "Does calling an AI a teammate change how carefully people check it?"
sources:
  - "[[2026-08-20 The Claude Code Guide For Startups]]"
  - "[[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]]"
  - "[[2026-11-17 The AI Daily Brief - 7 Things AI-Native Companies Do Differently]]"
  - "[[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]]"
  - "[[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]"
raw:
  - raw/articles/2026-08-20 The Claude Code Guide For Startups.pdf
  - raw/articles/2026-08-21 The AI-Native SDLC Playbook (Anthropic).md
  - raw/podcasts/2026-11-17 The AI Daily Brief - 7 Things AI-Native Companies Do Differently.md
  - raw/articles/2026-12-08 Unhobbling Agent Harnesses (Anthropic).md
  - raw/articles/2026-12-08 Our PRs Doubled Every 45 Days (Anthropic).md
related:
  - "[[Verification Bottleneck]]"
  - "[[Review at Volume]]"
  - "[[Repeated Attempts and Checkers]]"
  - "[[Harness Calibration]]"
  - "[[Advisory and Deterministic Controls]]"
  - "[[Tiered Autonomy]]"
  - "[[Just-in-Time Planning]]"
  - "[[Fix the Principle, Not the Example]]"
  - "[[Build for Rebuilding]]"
  - "[[AI-Native SDLC]]"
  - "[[Agent Fleets, Not Teammates]]"
confidence: medium
tags: [ai-native, software-engineering]
---

# Verification Layer

**Short answer.** Four things recur in teams that let agents ship code: written
invariants, evals, deterministic gates, and review agents. Have something other
than the author check the work, make findings prove themselves, and check
finished work, not every step. This is consistent across sources but rests on
vendor-collected testimonials, a podcast host's round-up and one toy benchmark;
nobody here has compared the components against each other. It is the building
half of [[Verification Bottleneck]].

## What verification is made of

The startup guide ([[2026-08-20 The Claude Code Guide For Startups]]) is the first source to itemize the verification layer.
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
  right human reviewers. Same trust-but-verify split as on
  [[Verification Bottleneck]]: agents do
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

## The enterprise version

[[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]] prescribes each of the four components for a regulated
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

## Not known

- **Which component matters most.** No source removes one and measures the
  effect.
- **Whether the checker must be a different model.** Shopify uses a different
  model, the SDLC playbook a fresh context window; no source compares the two.
- **How many eval cases are enough.** The playbook says 20 to 50 real tasks and
  gives no evidence for the number.
- **How the HBR study was run.** Its sample and method are not in `raw/`; only
  the podcast host's summary is.
