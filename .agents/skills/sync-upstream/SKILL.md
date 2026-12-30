---
name: sync-upstream
description: Port MycoForge template updates into this KB instance — diff the vendored tooling against the template repo at HEAD, apply what's wanted, bump the pinned template version. Use when the user says "sync upstream", "update the template tooling", or "pull template updates".
disable-model-invocation: true
---

# Sync this instance with the upstream template

This KB vendors full copies of the template's tooling (copy-and-own). Your job is
to port upstream improvements **selectively** into this instance, guided by the
config/code split: code should be byte-identical to the template; everything
instance-specific lives in `kb.toml`, so real conflicts are rare and usually mean
someone hard-coded instance data where it doesn't belong.

## Steps

1. **Read the pin.** From `kb.toml` `[template]`: the `repo` URL, the pinned
   `version`, and the `commit` this instance last synced to (the diff base).
2. **Fetch upstream.** `git clone --filter=blob:none <repo> <tmpdir>`, with
   history so the pinned commit is there to diff against. If the clone fails,
   stop and tell the user.
3. **Diff the vendored surfaces** this instance kept:
   - `scripts/`
   - `.agents/skills/`, minus three kinds of skill: ones pruned at onboarding;
     ones listed in `.agents/skills/VENDORED.md`; and any whose folder here
     holds a `.skill-sync` file, because another sync delivers those and a
     change made here would block its next update
   - the schema boilerplate of `AGENTS.md` (template contract, workflow
     scaffolding), leaving out this instance's own domain prose and extensions
   - `mcp/`, `.mcp.json` and `.codex/config.toml`, if the MCP server was kept
   - the headers of the ledgers in `staging/`, if it was kept
   - the keys of `kb.toml`, never its values

   What upstream changed is `git -C <tmpdir> diff <commit> HEAD -- <surface>`.
   A **local edit** is a vendored file here that differs from
   `git -C <tmpdir> show <commit>:<path>`. With no pinned commit, or one that
   upstream no longer has, compare with upstream HEAD and say that local edits
   can't be told apart from upstream changes.

   Also list every file a kept surface holds here that upstream no longer has:
   those are **upstream deletions**, unless the user says the file is their own.
4. **Present the plan.** Summarize each upstream change in a sentence and whether
   it applies here. List the local edits, the upstream deletions, and the skills
   left to another sync. A new `kb.toml` key is added with its comment; one whose
   upstream value is the template KB's own data (`[scout]` `topics` and `watch`,
   a glossary, lint terms) is added empty for the user to fill. A renamed key
   keeps this instance's values.
5. **Port what the user approves**, on a branch. Copy upstream file contents over
   the vendored copies. For a file with local edits, show the conflict and let
   the user pick. Three kinds of file are not a plain copy:
   - **Upstream deletions**: delete the ones the user approved.
   - **Ledgers** (`staging/ingest.md`, `staging/scout.md`): a new one gets the
     upstream header only, down to the first row or run section; an existing
     one keeps its rows and takes the new header.
   - **Identity** (`.mcp.json`, `.codex/config.toml`): after copying, replace
     the upstream `kb.toml` `[kb].slug` with this instance's.
6. **Verify.** Run `python3 scripts/lint.py` and the tooling tests:
   `uvx --with pytest pytest -q scripts .agents/skills`. With `mcp/` present the
   tests import the server's dependencies, so run
   `uv export --script mcp/server.py --no-hashes --quiet > "${TMPDIR:-/tmp}/mcp-reqs.txt" && uvx --with pytest --with-requirements "${TMPDIR:-/tmp}/mcp-reqs.txt" pytest -q scripts .agents/skills`.
   Fix or revert anything red.
7. **Record it.** In `kb.toml`, set `[template].version` to upstream's version
   and `[template].commit` to the upstream HEAD SHA you synced from, append a
   `schema |` entry to `wiki/log.md` naming what was ported and what was
   declined, and open the PR that `AGENTS.md` (Version control) asks for.

## Guardrails

- Never overwrite instance data: `kb.toml` values, wiki content, `raw/` —
  untouchable.
- Never edit a skill folder that holds a `.skill-sync` file, and never copy that
  file from upstream.
- Never re-add features this instance pruned at onboarding.
- If upstream and instance code genuinely diverged, prefer upstream and move the
  instance-specific part into `kb.toml` — that's the split reasserting itself.
