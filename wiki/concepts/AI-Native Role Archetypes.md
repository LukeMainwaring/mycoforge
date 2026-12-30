---
type: concept
created: 2026-07-23
updated: 2026-12-30
sources:
  - "[[2026-06-03 Running an AI-native Engineering Org (Anthropic)]]"
  - "[[2026-04-24 Y Combinator - How To Build A Company With AI From The Ground Up]]"
  - "[[2026-05-21 Y Combinator - How to Build a Self-Improving Company with AI]]"
  - "[[2026-05-06 The Founders Playbook (Anthropic)]]"
  - "[[2026-08-20 The Claude Code Guide For Startups]]"
  - "[[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]]"
  - "[[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]"
raw:
  - raw/articles/2026-06-03 Running an AI-native Engineering Org (Anthropic).md
  - raw/podcasts/2026-04-24 Y Combinator - How To Build A Company With AI From The Ground Up.md
  - raw/podcasts/2026-05-21 Y Combinator - How to Build a Self-Improving Company with AI.md
  - raw/articles/2026-05-06 The Founders Playbook (Anthropic).pdf
  - raw/articles/2026-08-20 The Claude Code Guide For Startups.pdf
  - raw/articles/2026-08-21 The AI-Native SDLC Playbook (Anthropic).md
  - raw/podcasts/2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today.md
related:
  - "[[AI-Native Company]]"
  - "[[Founder as Orchestrator]]"
  - "[[Verification Bottleneck]]"
  - "[[AI Software Factory]]"
  - "[[Everyone Ships]]"
  - "[[AI-Native SDLC]]"
confidence: medium
tags: [ai-native, org-design, hiring]
---

# AI-Native Role Archetypes

Who you hire and what roles mean once agents supply the throughput. Three
independent archetype sets so far:

**[[Jack Dorsey]]'s three** (secondhand via [[Diana Hu]]; [[Tom Blomfield]]
keeps only the first two):

- **IC** — everyone builds; prototypes, not pitch decks
- **DRI** — one person, one outcome, no hiding
- **AI founder** — leads the AI shift personally, never delegates it

**The Claude Code team's two hiring profiles** (first-party, from the team's
eng leader):

- **Creative builders with product sense** — "dreamers… passionate about
  shipping products that solve problems"
- **Deep systems experts** — e.g. hired specifically to build Claude Code on
  the Web ("run Claude everywhere")

**Anthropic's founder archetype** (first-party vendor prescription): the
[[Founder as Orchestrator]] — "much less individual contributor and much more
orchestrator of agents", with the founding pool expanded beyond engineering
backgrounds because AI dissolved the builder/ideas wall.

> [!claim] Hire for judgment and expertise, not raw throughput — the models supply throughput
> confidence: medium · status: supported
> evidence: "What I index on less… is raw throughput; the models handle that.
> The more important question is where you still need human expertise" —
> [[2026-06-03 Running an AI-native Engineering Org (Anthropic)]]. Consistent
> with Hu's one-person-does-a-team's-work framing.

> [!claim] Fixed role boundaries (engineer/PM/designer) blur in AI-native teams
> confidence: medium · status: supported
> evidence: "Our PMs code a lot now… nontraditional coders now being able to do
> more engineering, and you have engineers who take on things like content and
> design" — [[2026-06-03 Running an AI-native Engineering Org (Anthropic)]].
> First-party corroboration of the IC archetype: everyone builds.
> Multi-company corroboration in [[2026-08-20 The Claude Code Guide For Startups]]:
> lawyers at Crosby shipping product, Parahelp's non-technical co-founder
> shipping UI changes, Clay hiring "tinkerers" because "every role is
> becoming an engineering role" — with the limit that the division of labor
> survives past the 0→1 prototype. See [[Everyone Ships]]. Vendor-collected,
> so held at medium.

The [[AI-Native SDLC]] playbook ([[2026-08-21 The AI-Native SDLC Playbook (Anthropic)]])
adds the enterprise trajectory for the engineer's role: from one task at a
time, to steering several worktree sessions, "and eventually, to building
and monitoring loops" — the [[Founder as Orchestrator]] shift, one level
down. The product owner gains authorship of `intent.md` and `spec.md`
without an analyst or designer in between ([[Everyone Ships]]).

Adjacent norms from the same source: managers start as ICs and ship before
managing (flat-team principle), and onboarding ramp time is a headline metric —
"engineers ship real code now within their first week." Context gathering also
stops being a people-question: ask Claude, not the code's author.

## Ownership

> [!claim] Every agent workflow needs a named human owner of the outcome
> confidence: medium · status: supported
> evidence: the feature the host says is missing from [[Alex Lieberman]]'s
> list, summed up by a commenter: "Clear ownership and accountability. AI can
> automate a lot, but someone still needs to own the outcome. Every AI
> workflow should have a clear owner, measurable goal, and someone
> responsible when things go wrong… The best AI native companies won't just
> ask 'Can AI do this?' They'll also ask 'Who owns the result?'" —
> [[2026-09-06 The AI Daily Brief - How to Build an AI-Native Company Today]]. This is
> [[Jack Dorsey]]'s DRI archetype arrived at independently, and the playbook's
> one-policy-one-owner rule for skills ([[AI-Native SDLC]]) applied to every
> workflow. Held at medium: it is the one archetype every source agrees on,
> but none reports what happens when it is absent.

The host's conclusion from it is a fourth framing to add to the three below:
"everyone is becoming a manager of agents as well as an implement[er] of their
own work," which he calls "nothing short of a new management discipline" that
"applies not just to the current managers but to everyone" and will be
learned "through experience and failure." Note his own hedge on
[[Everyone Ships]]: everyone can build; not everyone will spend their day
managing agents.

The three sets don't map cleanly onto each other — Dorsey's are *modes of
accountability* (who owns what), the Claude Code profiles are *hiring filters*
(what expertise stays scarce), and the founder archetype is a *role
transformation* (what happens to an existing job when agents supply the
throughput). An onboarding-archetype scheme probably needs all three axes:
what a new person owns, why they were hired, and how their role reshapes
around orchestration.
