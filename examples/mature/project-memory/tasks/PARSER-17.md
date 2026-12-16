<!-- portable-project-memory:task-v1 -->
# Preserve the missing reading

## Task
PARSER-17

## Project
Weather parser

## Verified
2026-12-16

## Scope
Fixture A revision 3 in the local example. Other copies may lack the input.

## Objective
Preserve all ten slots, including the missing hour.

## Result
[Fixture A](../../fixtures/blank.csv) contains ten lines. Line four is blank. The fifth starts with 05.

## Open
Paused before checking parser output. No output was supplied.

## Next
Obtain the parser output for revision 3. Check that slot four is empty and slot five still contains hour 05.

## Latest
[Input verified, output pending](../journal/2026-12-16_0002_parser-pause.md)
