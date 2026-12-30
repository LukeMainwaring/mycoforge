---
type: concept
created: 2026-09-02
updated: 2026-12-30
sources:
  - "[[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]]"
  - "[[2026-08-20 The Claude Code Guide For Startups]]"
  - "[[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]"
  - "[[2026-08-27 WikiSkill - Compiling Agent Experience into Persistent Knowledge for Skill Evolution]]"
  - "[[2026-10-08 Building Effective Agent Automations (Anthropic)]]"
  - "[[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]]"
  - "[[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]"
raw:
  - raw/articles/2026-08-21 The AI-Native SDLC Playbook (Anthropic).md
  - raw/articles/2026-08-20 The Claude Code Guide For Startups.pdf
  - raw/podcasts/2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today.md
  - raw/papers/2026-08-27 WikiSkill - Compiling Agent Experience into Persistent Knowledge for Skill Evolution.md
  - raw/articles/2026-10-08 Building Effective Agent Automations (Anthropic).md
  - raw/articles/2026-12-08 Unhobbling Agent Harnesses (Anthropic).md
  - raw/articles/2026-12-08 Our PRs Doubled Every 45 Days (Anthropic).md
related:
  - "[[Skill Evolution]]"
  - "[[AI-Native SDLC]]"
  - "[[Verification Bottleneck]]"
  - "[[Tiered Autonomy]]"
  - "[[Self-Improving AI Loop]]"
  - "[[Company Brain]]"
  - "[[Fix the Principle, Not the Example]]"
  - "[[Unattended Agent State]]"
  - "[[Harness Calibration]]"
confidence: medium
tags: [ai-native, governance, guardrails]
---

# Advisory and Deterministic Controls

The control model underneath the [[AI-Native SDLC]]: an instruction the agent
reads is an advisory control, and any policy that must always hold needs a
deterministic layer behind it that fires regardless of what the model decides.

> [!claim] A skill makes violations rare; only a hook makes them close to impossible
> confidence: medium · status: supported
> evidence: "A skill is a control, though an advisory one. It makes Claude
> likely to apply the policy while the code is written, and nothing forces a
> session to comply with it. A policy that must always hold needs something
> deterministic behind the skill, such as a hook that blocks the action or a
> review pass that re-checks the policy at the PR. The skill makes violations
> rare and the hook makes them close to impossible" —
> [[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]].
> Corroborated by the practitioner framing in
> [[2026-08-20 The Claude Code Guide For Startups]]: "AI agents are not
> deterministic, but a lot of highly regulated work requires processes to be
> done the same way every time," hooks fire "regardless of what the model
> decides." Both Anthropic, one prescriptive and one collected from customers.

## The layers

Each layer closes a gap the one above leaves open:

1. **`CLAUDE.md` and skills** — advisory. The agent is likely to comply.
   Skill invocations show up in session traces, so non-compliance is at least
   visible.
2. **Hooks** — deterministic scripts that run before an action and can
   *allow*, *ask*, or *block*. Build-phase hooks block edits to protected
   paths, run the formatter after edits, keep credentials out of the diff,
   stop the agent editing test files during a fix. Every decision is logged
   with a timestamp to the OpenTelemetry export.
3. **Review pass at the PR** — re-checks the policy on the finished diff
   (`REVIEW.md` passes for bugs, security, compliance against `spec.md` and
   `plan.md`). Findings never approve or block on their own; branch protection
   keeps approval human.
4. **Permissions and managed settings** — who may override what. Team hooks
   live in `.claude/settings.json` and are reviewed like code; non-negotiable
   ones live in managed settings owned by the platform or IT admin, where
   `allowManagedHooksOnly` and `allowManagedPermissionRulesOnly` mean "no
   engineer, project file or command-line flag can widen the rules."
5. **Sandbox** — closes what permissions cannot: "A tool-level deny on
   WebFetch doesn't stop a shell command reaching the network; the OS-level
   domain allowlist blocks egress outright." Credential rules deny reads of
   `~/.ssh` and `~/.aws/credentials` and strip named secrets from every
   sandboxed command's environment; `failIfUnavailable` refuses to start
   without the sandbox.

The playbook's managed-settings example is offered as "a starting point to
tailor, rather than a recommendation to copy. Every deny trades against
capability."

## Placement rules

- **Build hooks are fast and scoped to the file that changed.** Heavier
  checks such as the full test suite belong at the commit or the PR.
- **Ask-hooks belong at the deploy gates, not in the build.** "An approval
  prompt during the build puts a person back on the critical path of all the
  sessions running in parallel." The human sits at the gate, not in the loop
  — see [[Tiered Autonomy]].
- **A block explains itself.** The reason and the route to approval appear in
  the agent's output.
- **Protect the feedback loop with a hook.** "An agent fixing code must not be
  able to weaken the check on that code," so a fix task cannot edit test
  files; the fallback is rejecting any review diff that touches a test
  ([[Verification Bottleneck]]).

## Governance as unlock

Two of [[Alex Lieberman]]'s features restate layers 4 and 5 from outside
Anthropic ([[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]).
Feature 28, "guardrails before features": agents "inherit the permissions of
whoever is asking and those permissions are enforced in the data layer. You
build the guardrails in, you don't have to relitigate it every time." That is
the deterministic layer as the host reads it, and the reason it is worth
building first: a permission enforced below the model is decided once.
Feature 26 is its organizational twin: governance "so frequently seen as a
blocker of innovation" is treated instead as "a transformation partner… a way
to unlock innovation," which is "only going to work if you have legal, HR, and
IT work in [lockstep] with the owners of the AI agenda, helping to design
the enabling policies." The host calls this "a key hallmark of truly great AI
native organizations versus those that are still kind of bolting AI on."
Consultant prescription; the playbook's managed-settings owner (the platform
or IT admin) is the role it describes.

## Diagnosing drift between the layers

The playbook's lagging indicator for a skill is review findings that cite its
policy, which should fall toward zero. When they don't, "either the skill isn't
triggering or its text has drifted from the official policy." That is a
measurable version of the drift check in
[[Fix the Principle, Not the Example]]: the review layer audits the advisory
layer. In [[Tom Blomfield]]'s loop anatomy ([[Self-Improving AI Loop]]) the
advisory controls are the policy layer and the deterministic ones are the
quality gate; the playbook is the first source to say which is which and where
each runs. The advisory layer is also where institutional knowledge lives — the
[[Company Brain]] as files the agent reads.

[[Skill Evolution]] is the model run as an experiment: WikiSkill holds the
harness fixed and evolves only the advisory layer (skills), while a
deterministic gate, a validation score the harness computes, decides what
stays ([[2026-08-27 WikiSkill - Compiling Agent Experience into Persistent Knowledge for Skill Evolution]]). The skill makes the behavior likely; the gate makes a bad
skill impossible to keep.

## Thinning the advisory layer

[[2026-12-08 Unhobbling Agent Harnesses (Anthropic)]] is about layer 1 only.
Its advice for current models is to cut advisory text that patched an older
model (re-check rituals, emphasis words, prescribed steps) and to give each
remaining rule its scope and reason. What it says to keep is the
deterministic side: "keep hard limits as backstops", "keep required
approvals", and "narrow tools that enforce a boundary". The two fit the
claim at the top of this page: instructions were never what made a policy
hold. See [[Harness Calibration]].

## A deterministic policy over model signals

Layer 3 above says findings never approve or block and approval stays
human. On its own repos Anthropic has since made the approval rule itself
a policy: Claude Approvals is "a deterministic system that runs a certain
set of checks on every change and defines who should approve it", which
"could be a human approval, code review, or any other signal we care about"
([[2026-12-08 Our PRs Doubled Every 45 Days (Anthropic)]]). The rule is
deterministic; its inputs are model classifiers that read the change, so
it can say "what kind of changes are allowed to be made to this file"
where a path rule can only say the file is sensitive. The classifiers are
tested on held-out history before they are switched on, and a monitor
fires "whenever our target metrics go off the rails."

Layer 4 has a counterpart too: a default policy, team overrides in nested
policy files, and one process for changing any policy or classifier. One
classifier loosens the rules on purpose, "break glass" for a PR that is
part of an incident response. The tiers this produces are on
[[Tiered Autonomy]]. None of this touches the claim at the top: the model
judges the change, and a rule outside the model decides what that
judgment is allowed to do.

## Unattended runs

Anthropic's daily-brief automation ([[2026-10-08 Building Effective Agent Automations (Anthropic)]])
is the model with no human at any layer during the run, and it leans on
layers 4 and 5 alone. The sources are text other people wrote that "can be
interpreted as instructions", so the design limits what following them could
do rather than trying to stop the reading: the GitHub token is read-only, the
reader's preferences store is mounted read-only, the sandbox reaches only
allowlisted hosts, and credentials never enter the sandbox (an opaque
placeholder is swapped for the real token as the request leaves). MCP tools
that would normally ask for approval are set to `always_allow`, which is
exactly why the token behind them is read-only. The authors state the
residual plainly: a planted instruction "can still change what the brief
says, including through the notes the agent keeps between runs. It can't
write to GitHub or edit your rules." A per-run spending cap is the last
deterministic layer, and a run that hits it pauses rather than fails. The
memory side of the same design is [[Unattended Agent State]].
