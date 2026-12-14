---
type: concept
created: 2026-12-14
updated: 2026-12-14
sources:
  - "[[2026-09-21 Software Factory - An Autonomy Maturity Model for the Enterprise (Factory)]]"
raw:
  - raw/articles/2026-09-21 Software Factory - An Autonomy Maturity Model for the Enterprise (Factory).pdf
related:
  - "[[AI Software Factory]]"
  - "[[Tiered Autonomy]]"
  - "[[Verification Bottleneck]]"
  - "[[Advisory and Deterministic Controls]]"
  - "[[Stigmergic Coordination]]"
confidence: low
tags: [ai-native, software-engineering, measurement]
---

# Agent Readiness

Whether a repository has the footing an unattended agent needs, counted
instead of judged. The one source so far is Factory's white paper
([[2026-09-21 Software Factory - An Autonomy Maturity Model for the Enterprise (Factory)]]),
a vendor document with no authors, references or date; the file is the
September 2026 one. [[Tiered Autonomy]] says autonomy is earned by guardrail
maturity; this is one proposal for how to count that maturity.

## The scorecard

Eight pillars, each a set of yes/no signals:

| Pillar | Example signals |
|---|---|
| Style and validation | linter enforced, type checker active, validation under 30 seconds |
| Build system | documented build, pinned dependencies, succeeds on fresh checkout |
| Testing | unit tests under 2 minutes, no external dependencies locally, flaky tests fixed |
| Documentation and instructions | an AGENTS.md, setup/build/test/deploy commands discoverable, updated with code |
| Dev environment and remote execution | cold start under 10 minutes, sessions survive disconnect, sandbox by default |
| Code quality | "files under 500 lines, functions under 50, complexity under 15" |
| Debugging and observability | structured logging, distributed tracing, metrics |
| Security and governance | branch protection, secret scanning, CODEOWNERS, dependency scanning |

A signal is worth 1, 2, 4, 8 or 16 points by the level it belongs to, and a
repository reaches a level at 5, 19, 36, 60 and 100 points: Functional,
Documented, Standardized, Optimized, Software Factory. Level 3 is "the
minimum bar for production-grade autonomous operation", and the paper says
of Level 5, "Few organizations reach this level."

> [!claim] A repository's readiness for unattended agents can be scored from binary, automatable signals, with a floor below which agents should not run alone
> confidence: low · status: supported
> evidence: "Signals are deliberately binary: present or absent, no partial
> credit and no subjective judgment. They should be automatable, actionable,
> relevant to autonomous execution, and fast to measure (under five minutes
> per repository)"; Level 3 (36 points) is the floor —
> [[2026-09-21 Software Factory - An Autonomy Maturity Model for the Enterprise (Factory)]].
> A vendor's framework for a product it sells (Agent Readiness reports). The
> paper shows no data that a score predicts how agents do in a repository,
> and gives no reason for the thresholds or the point weights.

The number for leadership is a share, not an average: "Organizational
Readiness = (Repositories at Level 3+ ÷ Active Repositories) × 100", because
"80% of our active repos are agent-ready" says more than an average score
of 73.2%. "The goal is to raise the floor, not to achieve perfect scores
everywhere." The paper calls readiness "a leading indicator" to be paired
with outcome metrics: cycle time, autonomy ratio (the share of work done
with minimal human intervention), code shelf life, incident MTTR and cost
per change. Those are close to Warp's and Anthropic's metrics on
[[AI Software Factory]].

## Why the whole lifecycle

> [!claim] Speeding up code generation alone improves overall delivery by about 10%
> confidence: low · status: supported
> evidence: "Most AI investment today targets a single step of the
> lifecycle: writing code. A 10x improvement on that one step yields only
> roughly a 10% improvement overall" —
> [[2026-09-21 Software Factory - An Autonomy Maturity Model for the Enterprise (Factory)]].
> Stated without data or the arithmetic behind it. It is the opening claim
> of [[Verification Bottleneck]] put as a number.

Two limits the paper states itself. The framework "enables precision in
execution, not prevention of poor design": it will not catch a wrong
architecture or product decision. And "Even the most advanced organizations
are only a small fraction of the way to fully autonomous signal-to-deploy",
a more modest reading than Spawn's account of its own hourly unreviewed
ships ([[Stigmergic Coordination]]).

Its outcome figures (7× faster feature delivery, −96.1% migration time,
72% of merged work with no human touch) are labeled only "measured across
enterprise deployments", with no method or sample, so nothing here rests on
them.

## Relation to this KB

`scripts/lint.py` and `/audit` are already binary, automatable signals for
this repository. Whether to count them into a level is recorded as a schema
implication in the ingest's log entry; nothing was changed here.
