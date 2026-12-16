# Resume one task without losing another

Use task handoffs when assignments overlap, a pause must survive a switch, or someone asks for a separate resume point. A single ongoing task can keep the two-file setup. No service or installation is required.

## Select the task

Verify the active project, assignment, checkout and input revision first. Use the project’s designated writer. For Beads or another tracker, follow its role and assignment rules. The tracker owns task status. A task page records evidence and next checks only. For [delegated tasks](ROLES.md), workers report to the lead. Preserve unfinished assignments and expected evidence in the handoff’s Open and Next fields.

For a v4 project, look in `project-memory/tasks/<ID>.md`. Preserve the exact case of an approved ID such as `PARSER-17`. Use at most 100 ASCII letters and digits with single internal hyphens or underscores. Avoid Windows device names, private identifiers, case collisions and redirected paths. If no safe ID exists, use an agreed public project alias or return an unsaved summary. Never claim an unmarked file. Leave earlier `CONTEXT_INDEX.md` layouts with their own writer.

## Save before switching

1. Before replacing the current handoff, preserve changed pause details for the outgoing task. Use its marked page or create one when authorized. If you cannot preserve those details, leave the current context intact and return the [transfer summary](CHECKPOINT.md).
2. For a verified milestone, follow the journal rules in `CHECKPOINT.md`. Put `<!-- task:PARSER-17 -->` directly below the event marker, with the real ID. A pause alone does not need a new journal entry.
3. Write the task page after its evidence, then update the shared context last. Preserve the existing lock and stop on conflicts. Do not copy other assignments into the page. Use the same fields and 300-word limit as the project handoff, plus the required Task heading. Use `## Task` for the active ID in the shared context. You may link relevant task pages under `## Resources` with a direct path such as `[Paused parser](tasks/PARSER-17.md)`. Only link marked task handoffs there.
4. Keep two independent pointers. Global Latest points to the newest record across the project. Task Latest links to the newest record for this ID, or contains only `None` when there is no record. An existing untagged record may be linked after manual verification. Leave historical records intact.

Example for `project-memory/tasks/PARSER-17.md`

```markdown
<!-- portable-project-memory:task-v1 -->
# Preserve empty rows

## Task
PARSER-17

## Project
Weather parser

## Verified
2026-12-16

## Scope
Fixture A revision 3. Output is local to the first checkout.

## Objective
Keep ten hourly slots.

## Result
The input has ten lines, including a blank fourth line.

## Open
The parser output is missing in this checkout.

## Next
Obtain the revision 3 output. Confirm slot four is blank and hour 05 remains in slot five.

## Latest
[Input checked](../journal/2026-12-16_0002_parser-pause.md)
```

## Resume elsewhere

Read the assigned page and verify its record, the active files and any later correction. Never treat another task’s global Latest as proof for this task. Compare the exact input revision and availability of uncommitted work. A missing fixture, checkout change or unavailable CLI belongs in the handoff limits. Share only approved records. Never transfer a live database or raw environment.

Example transfer

> Resume PARSER-17 in Weather parser at fixture A revision 3. Read `project-memory/tasks/PARSER-17.md` and its linked record. The input count was reported as ten. To verify it, open `fixtures/blank.csv` from that revision. The parser output is missing. Nothing was committed or synchronized. Ask for the matching output before claiming success.

Recovery is read-only. For a missing task page, look for the newest matching task marker and verify its evidence. If the only available material is a summary, distinguish what was reported from what you independently checked.
