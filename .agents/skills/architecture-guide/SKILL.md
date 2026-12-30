---
name: architecture-guide
description: Write or update a wiki's architecture guide under architecture/, covering what it knows and how it works, and optionally render a topic's diagram.
argument-hint: "[check | full | render <topic>]"
disable-model-invocation: true
---

The **architecture guide** lives in `architecture/`. It has two **kinds** of page, each with its own overview:

- `kind: content`: what the wiki knows, and how its pages and claims relate. Its sources are wiki pages and raw files. The overview is `The Knowledge Map.md`.
- `kind: machinery`: how the wiki works, such as its layers, its write and read paths, and its checks. Its sources are `AGENTS.md`, the scripts and the skills. The overview is `The Machinery.md`.

Every wiki gets the content kind. Write the machinery kind when the wiki already has it or the user asks for it: a wiki that shares its machinery with a template needs only the content kind.

**One overview page per kind is the whole guide by default.** It covers its subject as **focuses**, one short part each under "How it works". A **topic** page (one way of looking at the subject, such as "the write path" or one cluster of related pages) sits beside it only when the user asks for that page. Never propose, offer or write one otherwise. The overview lists the topics that exist. `diagrams/` holds rendered diagrams and is not a page. The reader is someone technical who is new to this wiki. Every page follows [`page-template.md`](page-template.md).

Read a page's `watches:` paths before writing or changing it, and write only what they show. A content page's claims come from the pages it maps and their raw sources, cited by wikilink. A machinery page's reasons come from decision records and `AGENTS.md`. Where no reason or source is written down, say so.

Diagrams are drawn by the `architecture-diagram` skill. Give it the page, the folder `architecture/diagrams/`, the reader above, and the citation form: whole files, never line ranges.

## Fit the wiki

Read the wiki's `AGENTS.md` first. Wikis differ, and its rules win over this skill on frontmatter, page names, the index, the log, and which pages an agent may edit. Then see what it has:

- **An index and a log**: add each new page to the index, and log each run in the wiki's own format.
- **A linter**: run it at the end of a run. If it rejects `type: architecture`, report that and leave the linter alone.
- **An audit script with an `--architecture` option**: use it to find stale pages. Otherwise use the git commands below.
- **A home page**: link the overviews from it, if the rules let you edit it.
- **Rules for architecture pages**: the page type, an index group, a log operation, and how the work is committed. Where `AGENTS.md` lacks these, propose the lines to the user with the overview, and make that change the way the wiki changes its own rules.

Where the wiki has none of these, skip that step.

## Pick the run

- A kind with no overview page: **first run** for that kind.
- Argument `check`: **find stale pages** (and stale diagrams), **find new entries**, report both, and stop.
- Argument `full`: rewrite every page in both topic lists from its sources, **find new entries**, then **report**.
- Argument `render <topic>`: redraw that topic's diagram with `architecture-diagram`, **land** it, then stop. No page text changes.
- Otherwise: **find stale pages**, **update** them, **find new entries**, then **report**.

The guide describes committed state: every comparison runs from a page's `commit:` to `HEAD`. When the working tree has uncommitted changes under a page's `watches:`, say in the report that they will be picked up once committed.

## First run

1. For content, read the index and any overview page, then group the main pages by tags and by which pages link each other most. For machinery, read `AGENTS.md`, the decision records, and the skills' `SKILL.md` files. Propose the overview's focuses: the few that carry the subject, one per cluster for content.
2. Wait for the user to confirm or change the list.
3. Write the overview, and a topic page only for each one the user asked for. Then check every sentence and every Mermaid arrow against the page it cites: it says no more than that page does, and a claim keeps its strength, so one founder's account, a low confidence or a `contested` status still shows.
4. Do the steps from **Fit the wiki** that apply. Done when the overview and every topic asked for has a page with all template sections and `commit:` and `watches:` set, and the linter passes if there is one.

## Find stale pages

With the audit script:

```bash
python3 scripts/audit.py --architecture
```

Without it, for every page, overviews included:

```bash
git diff --name-only <commit> HEAD -- <watches>
```

A page is **stale** when any watched file changed or the commit no longer exists. A page whose Diagram section has a "Rendered with archify" link also has a rendered diagram, and its `candidate.json` records the commit it was drawn at in `meta.repository.revision`. Compare from that commit over the same paths: the **diagram is stale** when any file changed, even if its page is current.

Done when every page and every rendered diagram is marked stale or current, with the changed files listed for each stale one. A page with no `watches:`, or one whose check failed, is **incomplete**, never current.

## Update

For each stale page:

1. Read the diff of its changed files and the page.
2. Edit the sentences, diagram nodes, and explanation the change touches, and check them as in step 3 of **First run**. Leave the rest of the page exactly as it is, so the page's own diff shows what changed in the subject. A content page whose mapped claim changed status cites the new source and updates "Where the tensions are".
3. Set `commit:` to `HEAD`'s commit and `updated:` to today, and add or drop `watches:` paths if the topic's files moved. A change that leaves the page's story intact still gets the new commit. An overview is the exception: edit its text here, but its `commit:` is set at the end of **find new entries**, since that step uses the old commit.

When any topic page changed, re-read its overview and fix whatever no longer matches it.

## Find new entries

Each overview's frontmatter has a `new_entries:` list of directories. The audit script's `new under` lines list what was added there since the overview's commit. Without the script:

```bash
git diff --name-only --diff-filter=A <overview commit> HEAD -- <new_entries>
```

For each addition (a new skill or script for machinery; a new concept, synthesis, or raw source for content), read enough to judge whether an existing page already explains it. A page listing the directory in `watches:` is not the same as explaining what was added. Report the ones no page explains as possible additions to an existing page, usually a line or a focus in the overview.

Outside `check`, wait for the user's decision on each, then set the overview's `commit:` to `HEAD`'s so settled entries are not raised again. A page is added or removed only when the user asks.

## Report

List each page touched, the changed files that triggered it, and one line on what you edited. List current pages as a count, then any new entries and what was decided. List each stale diagram with the files that made it stale. Run the linter and fix what it reports about the pages you touched, then log the run. Then offer to redraw each stale diagram. For each the user accepts, use `architecture-diagram`, then **land** it. A declined stale diagram stays stale and is listed again next run; `render <topic>` picks it up later.

## Land

Commit, and push or open a pull request, the way the wiki's `AGENTS.md` says. For a rendered diagram, wait for the user's look before it merges.
