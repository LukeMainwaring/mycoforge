---
name: architecture-diagram
description: House rules for rendering a diagram with archify. Use when the architecture-guide skill renders a topic, or before drawing or redrawing any archify diagram kept in a repo.
---

A **rendered diagram** is standalone HTML that the archify skill draws from a spec, `candidate.json`. This skill says what to draw and how to judge it. Archify's own guide (`guide --draft <type>`) holds field names, sizes and text limits, and they change between releases: read them there each time.

If the archify skill is not installed, say so and stop. The page's Mermaid diagram stands without a rendering.

## What the caller gives you

- the **page** the diagram belongs to, with its Mermaid diagram and its source paths
- the **diagrams folder**, holding one folder per topic
- the **reader**
- the **citation form**: files with line ranges, or whole files only

With no caller, take these from the user's request and the repo's existing diagrams.

## Rules

1. **Fit one screen.** The whole graph reads at 1440 × 900. Decide what to draw before placing anything. When it does not fit, cut it or move detail to a card. A sequence diagram holds about a dozen messages.
2. **Short text on the diagram, explanation in cards.** Keep box names to a word or two, since archify shrinks or wraps long ones. Keep an arrow's label shorter than the arrow; no archify check catches one that is too long, and in a sequence with seven participants the room is about 17 characters. A `tag` is hidden in the default view, so a fact the reader needs goes in a sublabel or a card. A step with no arrow of its own goes in a card too.
3. **Place boxes; let archify size and route.** Choose positions by type:
   - `dataflow`: the main path on one row, side branches on the rows above and below it, each on the side of the box it ends at.
   - `architecture`: `layout.mode` set to `grid`. Rows are the page's layers. Put each box in the column of what it connects to most.
   - `sequence`: the order of participants and the message times. Leave the canvas size unset.

   Render that first. For a crossing or a crowded label, move a box, and only then choose the side an arrow leaves or enters. Never set pixel positions, sizes or routes. When one arrow stands for many, pick the true example that draws cleanly and say in a card that it is an example.
4. **Mark only what the page marks.** Use a dashed line or a boundary only where the page makes that claim. Highlight a main path only when the page itself names one, even though archify's guide says to always mark it; a page's one idea to remember is not a path. Give every line style and box color that the type's legend accepts an entry in the page's own words.
5. **Every arrow is true on its own.** Read each one as a sentence, from box, label, to box, and check it against the source, not only the page. A card or caption may add to it, never correct it. If the page's Mermaid has the same wrong arrow, the page is fixed first.
6. **Leave out archify's own links.** Set `meta.feedback_links` to `false`.
7. **Look at the picture.** Tangled layouts pass every automatic check, so only your eyes catch them.

Add a rule only after a real render failed without it.

## Draw

1. Choose the type: `sequence` for a path something takes, `dataflow` for where data comes from and goes, `lifecycle` for phases, `architecture` for structure or a map of related pages.
2. Read the page's sources at `HEAD`. The drawing must agree with the page's Mermaid on what the pieces are, how they relate and which boundaries they sit in. If the sources contradict the page, stop and report it: the page is fixed first.
3. Write the spec in `<diagrams folder>/<topic-slug>/`, with the HTML named `<topic-slug>.html`. Set `meta.repository.revision` to `HEAD`'s full commit and cite sources in the caller's form.
4. Run `finalize` with `--repo-root`, then `visual-check <html> --summary --require-provenance --out-dir <scratch>`. Use a new `--out-dir` for each run, because archify will not overwrite earlier evidence.
5. Open the 1440 × 900 captures, light and dark. Fix the spec and repeat until both show all of this: the whole graph, the main path, if marked, easy to follow, no avoidable crossing, every label readable and clear of boxes, borders and arrowheads, the legend clear of the toolbar.
6. Delete every other file archify wrote there, including those from failed runs, so the folder holds only the spec, the HTML and any `-previous.html`.

If a capture could not be made or opened, say so instead of claiming the diagram looks right.

## Redraw

When the folder already has a `candidate.json`:

1. Rename the HTML to `<topic-slug>-previous.html` and check that git ignores it. The user compares old with new, and it is deleted once they decide.
2. Read the diff of the page's sources from the spec's `meta.repository.revision` to `HEAD`, and change what it touches. Check every citation, including ones that still resolve: lines move.
3. Keep the rows, columns and arrow sides that still work. Remove pixel positions, sizes and routes left by older versions.
4. Continue from step 3 of **Draw**.

## Hand over

Add or update the diagram's row in the diagrams folder's `README.md` (topic, type, HTML path), and the page's `Rendered with archify` link. Give the user the paths of the new HTML and the previous one, and say what you checked and any flaw that remains. The user's look is the final check.
