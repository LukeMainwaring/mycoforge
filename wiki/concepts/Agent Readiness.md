---
type: concept
created: 2026-12-14
updated: 2026-12-30
summary: Factory's yes/no scorecard for whether a repository is ready for unattended agents; one vendor, no data behind it
answers:
  - Is this repository ready for agents to work in unattended?
  - What are the levels or pillars of agent readiness?
---

# Agent Readiness

**Short answer.** Factory, a vendor, scores a repository on yes/no signals across eight pillars and says agents should not run alone below Level 3 (36 points). It is a usable checklist. Nothing in the paper shows that a score predicts how agents do, so treat the thresholds as arbitrary.

## Claims

### A repository's readiness for unattended agents can be scored from yes/no signals, with a floor below which agents should not run alone
basis: argued
- [[sources#factory-paper]] "Signals are deliberately binary: present or absent, no partial credit and no subjective judgment."
- Limits: a framework for a product Factory sells. No data links scores to results, and no reason is given for the point weights.

### Speeding up code generation alone improves overall delivery by about 10%
basis: argued
- [[sources#factory-paper]] "A 10x improvement on that one step yields only roughly a 10% improvement overall"
- Limits: no data or arithmetic. It is the opening claim of [[Verification Bottleneck]] with a number attached.

## The scorecard

| Pillar | Example signals |
|---|---|
| Style and validation | linter enforced, type checker active, validation under 30 seconds |
| Build system | documented build, pinned dependencies, succeeds on fresh checkout |
| Testing | unit tests under 2 minutes, no external dependencies locally, flaky tests fixed |
| Documentation and instructions | an AGENTS.md, setup/build/test/deploy commands discoverable, updated with code |
| Dev environment and remote execution | cold start under 10 minutes, sessions survive disconnect, sandbox by default |
| Code quality | files under 500 lines, functions under 50, complexity under 15 |
| Debugging and observability | structured logging, distributed tracing, metrics |
| Security and governance | branch protection, secret scanning, CODEOWNERS, dependency scanning |

| Level | Points to reach it | Each signal at this level is worth |
|---|---|---|
| 1 Functional | 5 | 1 |
| 2 Documented | 19 | 2 |
| 3 Standardized, the floor | 36 | 4 |
| 4 Optimized | 60 | 8 |
| 5 Software Factory | 100 | 16 |

The headline number is the share of active repositories at Level 3 or above, not an average score. The paper calls readiness "a leading indicator" to pair with outcomes: cycle time, autonomy ratio (share of work done with minimal human help), code shelf life, incident MTTR and cost per change.

The paper names two limits of its own: the framework "enables precision in execution, not prevention of poor design", and even the most advanced organizations are "only a small fraction of the way" to a fully autonomous pipeline.

## Not known

- Whether a higher score goes with better agent results anywhere.
- How the outcome figures (7× faster delivery, 96.1% less migration time, 72% of merged work with no human touch) were measured. The paper gives no method or sample, so nothing here rests on them.

## Go to

- [[Tiered Autonomy]]: how much to let an agent do once the guardrails exist.
- [[AI Software Factory]]: the maturity model beside other accounts of a factory.
- [[Stigmergic Coordination]]: Spawn, which claims far more autonomy than this paper thinks anyone has.
