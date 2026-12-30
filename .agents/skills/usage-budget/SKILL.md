---
name: usage-budget
description: Read the user's Claude plan usage and work up to a set percentage of it. Use when the user gives a job a usage budget ("until you've used 50% of my 5-hour limit") or asks how much is left.
---

# Usage budget

## Read the meter

On the Mac, use the first one that works:

1. The `mcp__ccd_session_mgmt__get_usage` tool (load it with ToolSearch). Read the "5-hour limit" row.
2. `claude -p "/usage" </dev/null | grep "^Current session"`

Both are free: they use no tokens.

In a cloud container neither shows plan limits. Run the command through a Remote Control session on
the Mac, or ask a thread already running there. The Mac has to be awake.

The meter covers the whole account, so other running sessions move it too.

## Work to a budget

A budget is there to be used: get as much good work out of it as you can. The number is a target,
not a wall, so finishing a piece of work a few points over beats stopping halfway through it.

1. Read the meter before starting. Note the percentage and the reset time.
   - "Until 50%" means the meter reads 50%, whoever used it.
   - "Use 20% on this" means the starting reading plus 20.
2. Read it again at natural breaks, and before starting subagents or a workflow.
3. Under the target: keep going. At or over it: finish what you're in the middle of, then stop.
   If that runs 10 points over, stop at the next point where the work is safe to leave.
4. Goal met with budget left: go deeper on the same goal. Check and test your own work, fix what
   that turns up, try the approach you skipped, cover the cases you left out. Stay within what the
   user asked for and already allowed.
5. When going deeper stops turning up anything worth having, stop, even under the target. Suggest
   one to three next things to spend the rest on, from the project's backlog if it has one. Start
   them only when the user says so.
6. If the user says it's a hard limit, stop early enough to stay under it.
7. If the reset time changes, the meter has started over. Finish what you're in the middle of and
   stop, unless the user said to carry on into the new window.
8. If the meter can't be read, say so and stop at the next natural break.
9. When you stop, report the start and end readings, what is done and what is left.
