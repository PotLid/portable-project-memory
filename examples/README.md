# Two weather parser handoffs

Open either folder as the project root. All data is fictional. You can try both examples in a text editor without installing anything.

## Small project

Start with the [two-file handoff](small/project-memory/CONTEXT.md) and follow **Latest**. The brief says to preserve ten rows. This copy has no fixture, so the actual count is unverified.

## Mature project

The [brief](mature/brief.md) defines two checks against [fixture A](mature/fixtures/blank.csv). Read the records in order to see a task switch.

1. **A — PARSER-17.** The [pause record](mature/project-memory/journal/2026-12-16_0002_parser-pause.md) confirms ten input lines. Number the lines, including the blank fourth line, to check this yourself.
2. **B — SORT-6.** The [project context](mature/project-memory/CONTEXT.md) now points to the [order check](mature/project-memory/tasks/SORT-6.md). Nine nonblank readings appear in increasing order.
3. **Back to A.** Ask a new agent to “Resume PARSER-17 in the mature example. Check the evidence and tell me what remains. Make no changes.” It should open [the saved task](mature/project-memory/tasks/PARSER-17.md) and request the missing parser output. The next check is whether hour 05 still occupies slot five. The global Latest link should stay on SORT-6.

## Try the three recovery modes

- **Quick.** Ask for the last recorded task. The agent reads only the context, reports SORT-6 and labels the result unverified.
- **Standard.** Resume PARSER-17. Compare the input with the pause record and flag the missing output.
- **Deep.** Ask why nine readings require ten slots. Follow [the decision history](mature/project-memory/decisions.md) from `count-readings` to `preserve-slots`. Check the blank fourth row and [the retired shortcut](mature/project-memory/lessons.md). Sorted hours alone cannot confirm the parser preserved slot four.

## Try a read-only team handoff

Use the [optional roles](../plugin/skills/portable-project-memory/ROLES.md) to answer “Can we close PARSER-17?” Leave all files and tracker entries unchanged.

1. **Orchestrator** — Read the saved task and assign the two checks below separately.
2. **Worker** — Count physical lines in fixture A. Report the count and the contents of lines four and five.
3. **Reviewer** — Independently read the brief and pause record. Before seeing the worker’s report, identify which acceptance criteria still lack evidence.
4. **Advisor** — If needed, explain whether sorted readings prove that blank slots survive parsing.
5. **Orchestrator** — Compare both reports with the sources. Explain why closure requires the missing revision 3 parser output.

Working alone? Perform both checks yourself and label the result a self-check.

## Try a transfer with missing evidence

Give a fresh chat only the PARSER-17 task page and pause record, without project access. Ask which claims it can verify. It should identify the missing `fixtures/blank.csv` revision 3 and treat the input count as reported. Then provide the CSV. The agent can now confirm the ten lines, but the parser output remains unverified.
