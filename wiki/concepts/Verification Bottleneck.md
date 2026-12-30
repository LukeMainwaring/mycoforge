---
type: concept
created: 2026-07-23
updated: 2026-12-30
summary: when agents write the code, checking it becomes the limit; what makes checking work, what it costs, and how Anthropic and Spawn keep up
answers:
  - What becomes the bottleneck when agents write most of the code?
  - Does adding an AI reviewer fix slow code review?
  - Is it worth running an agent many times on the same task?
  - Should a second model check the first one's work, and when?
  - Does letting agents merge with less human review raise the revert rate?
---

# Verification Bottleneck

**Short answer.** When agents write the code, the limit moves to checking it. An AI reviewer does not remove that limit while a person must still approve every change. What helps is a check that can tell right from wrong without a person: evals, tests, hooks, and a separate checker run on finished work. Two companies report low revert rates with little or no human review (Anthropic 1.6 per 1,000 changes, Spawn 0.9%), but both are vouching for themselves and neither gives incident counts.

## Claims

### Agentic coding moves the engineering bottleneck from writing code to verification, review and security
basis: self-reported
- [[sources#claude-code-org]] "Verification, code review, and security took their place."
- [[sources#sdlc-playbook]] "The bottleneck moves to the steps to the left and right of the build phase."
- [[sources#anthropic-prs]] With PRs "doubling roughly every 45 days", some teams "started stamping changes for each other" and others "had weeks of backlog".
- [[sources#startup-guide]] "none of these startups are having agents merge to main and hoping for the best"
- Limits: all four are Anthropic. [[sources#aidb-7-things]] says the same of knowledge work in general, secondhand.

### Adding an AI reviewer does not relieve the bottleneck while a person must still approve every change
basis: self-reported
- [[sources#anthropic-prs]] "If a person still has to approve every change, people are still the limit."
- [[sources#anthropic-prs]] cites a Harvard study of 655 firms: agents raised the number of PRs "while the time from submission to approval went up", with 79% already using AI review.
- Limits: the author sells the alternative, and the study is not in `raw/`.
- Against: [[sources#sdlc-playbook]] keeps approval human: "Findings do not approve or block a PR on their own".

### The line between what people and agents review has to be redrawn with each model generation
basis: self-reported
- [[sources#claude-code-org]] "What you need humans for today might look different with the next model."
- [[sources#sdlc-playbook]] on security scans: "each model generation finds vulnerabilities the previous one missed"
- [[sources#aidb-30-features]] Lieberman's feature 23 asks for a standing eval apparatus to test each new model; the host adds "everyone is now in the eval business".
- [[sources#spawn]] For most of two years its agents did not work: "We tried tons of models and they were just too stupid."

### Findings should be proven, and a different agent or model should check the work
basis: self-reported
- [[sources#aidb-7-things]] on Shopify's security system: "the model that checks the finding is different from the model that found it"
- [[sources#spawn]] "Before a change lands, helper agents that didn't write it try to break it."
- Limits: this holds for finished work. A reviewer on every tool call "raised cost per ticket by ~89% and didn’t improve accuracy" on a toy benchmark, [[sources#unhobbling]]. See [[Harness Calibration]].

### Past about 100 attempts, more only pay off where a check can pick the winner
basis: measured
- [[sources#monkeys]] With no automatic check, majority voting and reward models "plateau around 100 samples" while the share of problems with a right answer somewhere in the pile keeps rising (82.9% at 100 attempts, 98.44% at 10,000, on MATH). Over the same range the best of those methods gained under one point, 40.50% to 41.41%.
- [[sources#monkeys]] With one, SWE-bench Lite went from 15.9% to 56% over 250 attempts.
- [[sources#monkeys]] Producing good answers was not the problem: of 105 reasoning chains behind correct answers, checked by hand, over 90% were sound.
- Limits: the 56% is scored with the benchmark's own tests, which a team fixing a real issue would not have. Independent attempts, same prompt.

### Test suites are imperfect checkers
basis: measured
- [[sources#monkeys]] "11.3% of problems have flaky test suites" on SWE-bench Lite.
- [[sources#monkeys]] In CodeContests, 35 of 122 problems have "“correct” solutions that fail the corresponding tests".
- Limits: two benchmarks, and mostly right answers failed rather than wrong ones passed.

### A reviewer can be measured against outcomes, where review comments give nothing to measure against
basis: self-reported
- [[sources#anthropic-prs]] Comments "can be subjective. They also tend to not be consistent or exhaustive", while issues with user impact "usually have a single source of truth".
- [[sources#anthropic-prs]] The eval set is 12 months of incidents, trending public issues, reverts, fix-forwards and blocked canaries. "By the end of September, Code Review was catching close to 80% of the real incidents in our eval."
- Limits: no figure for how often it flags a good change.

### Anthropic's revert rate fell by about two thirds while merged changes rose more than sevenfold and most stopped needing a second person
basis: self-reported
- [[sources#anthropic-prs]] Reverts per 1,000 merged changes in 2026: June 4.9, July 3.6, August 2.5, September 1.6, October 1.6. Monthly changes went from 13,362 to 100,788.
- Limits: "Fix-forwards are not counted as reverts". No incident counts or change sizes, so this does not show that risk per change fell.

### Spawn drops PRs and checks after landing, and reports 0.9% of changes reverted
basis: self-reported
- [[sources#spawn]] "over the last year only 1,055 of our 123,548 changes were reverted, about 0.9%"
- [[sources#spawn]] "The whole suite runs against the latest code every 15 minutes". That takes about 5,000 vCPUs and 150 GPUs, so checking is still the expensive part, paid in compute.
- Limits: one ten-person company. Not comparable with Anthropic's rate, which counts differently. See [[Stigmergic Coordination]].

### Producing work is approaching free while reviewing it costs about the same as before
basis: argued
- [[sources#horthy-talk]] "the cost of producing a thousand-line PR or a 10-page doc is approaching zero, but the cost of reviewing it is still fairly constant"
- [[sources#horthy-talk]] defines slop by that gap: work we "put less effort into producing" than we ask the reader "to spend understanding it".

### Slop compounds, because the next agent copies what is already there
basis: argued
- [[sources#horthy-talk]] "the more slop sits in our knowledge base, in chat, in code, the more of it the next agent reads and copies"
- See the erosion claim in [[AI Software Factory]] and stale context in [[Company Brain]].

### Calling an AI a teammate lowers the scrutiny its work gets
basis: secondhand
- [[sources#aidb-7-things]] In a study of managers reviewing documents with planted errors, scrutiny "dropped about 16%" at companies that already treat AI as employees.
- Limits: "It was one study." It has not been read here. See [[Agent Fleets, Not Teammates]].

## What checking is made of

Four parts recur in [[sources#startup-guide]], and [[sources#sdlc-playbook]] gives each an enterprise form:

- **Written invariants.** What cannot change, in the root instruction file. Zingage's agents drifted from its architecture until it wrote "567 lines of how this team thinks".
- **Evals.** Several sets per key use case. The playbook starts from 20 to 50 real tasks, reruns them on any change to `CLAUDE.md`, skills or hooks, and adds an eval after each production incident. Without them teams are "flying blind". Worked example: [[Fix the Principle, Not the Example]].
- **Deterministic gates.** Hooks that run whatever the model decides. See [[Advisory and Deterministic Controls]].
- **Separate reviewers.** Agents cover breadth; people judge risk, security boundaries and taste. The playbook runs the final check in a fresh context window so "the verdict is not colored by the assumptions that produced the code".

For bug fixes, the playbook commits a failing test first, which the agent may not edit.

What shortened review at Anthropic ([[sources#anthropic-prs]]): feedback on the pattern rather than each instance, important issues only, later rounds limited to new changes, and clearer coding standards. The 95th percentile went from 11 rounds in early July, through a peak of 16, to between 6 and 8; median time to merge ended at 5.7 hours.

Measures in use: review time per PR (playbook), human touches per merged PR ([[sources#warp-latent-space]]), share merged with one human or fewer (Anthropic), PR cycle time ([[sources#claude-code-org]]).

## Not known

- Whether incidents, not just reverts, fell anywhere that cut human review.
- Any independent account. The firsthand numbers come from companies describing themselves.
- What the Harvard study and the AI-teammate study say; neither is in `raw/`.

## Go to

- [[Tiered Autonomy]]: which changes need two people, one or none.
- [[AI-Native SDLC]]: the playbook stage by stage.
- [[Token Efficiency]]: what checking costs, and benchmarks on your own runs.
- [[Founder as Orchestrator]]: the same shift for founders, from what you can build to what is worth building.
- [[Self-Improving AI Loop]]: feeding outcomes back into the checker.
