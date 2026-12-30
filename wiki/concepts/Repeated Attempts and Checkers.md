---
type: concept
created: 2026-12-30
updated: 2026-12-30
answers:
  - "Does running an agent many times on the same problem help?"
  - "How many attempts are worth generating?"
  - "Can I trust a test suite to pick the right answer?"
sources:
  - "[[2024-07-31 Large Language Monkeys - Scaling Inference Compute with Repeated Sampling]]"
raw:
  - raw/papers/2024-07-31 Large Language Monkeys - Scaling Inference Compute with Repeated Sampling.md
related:
  - "[[Verification Bottleneck]]"
  - "[[Verification Layer]]"
  - "[[Review at Volume]]"
confidence: medium
tags: [ai-native, software-engineering]
---

# Repeated Attempts and Checkers

**Short answer.** More attempts keep raising the chance that a correct answer is
somewhere in the pile, but past about 100 they only pay off if a check can pick
it out. Tests are the usual check and they are imperfect: some are flaky, some
reject correct solutions. All of this is one paper on mid-2024 open models, so
trust the shape of the result, not the scores. It is the benchmark case of
[[Verification Bottleneck]].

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
of them sound. This is the same shape as the opening claim of
[[Verification Bottleneck]], in a benchmark setting.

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

## Not known

- **Whether the numbers hold for current models.** No source here repeats the
  experiment on newer ones.
- **What feedback between attempts adds.** Every attempt was independent. The
  authors say execution feedback "should improve solution quality" and leave
  the cost tradeoff open.
- **How often a wrong solution passes the tests.** The paper names the risk;
  its two worked examples are about flaky tests and rejected correct answers,
  and it gives no rate for wrong answers passing.
