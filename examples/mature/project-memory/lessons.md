# Counting and ordering

## Check missing hours first
<!-- knowledge:missing-hours -->
- Status — active
- Scope — Fixture A revision 3
- Source — [Input check](journal/2026-12-16_0002_parser-pause.md) and [order check](journal/2026-12-16_0003_sort-check.md)
- Verified — 2026-12-16

The CSV has ten lines and nine readings. Inspect blank lines before concluding that the parser dropped a row. The sorted hours alone do not prove that the output keeps the blank fourth slot.

## Infer completeness from sorted hours
<!-- knowledge:sorted-means-complete -->
- Status — deprecated
- Scope — Earlier weather imports
- Source — [SORT-6 findings](journal/2026-12-16_0003_sort-check.md)
- Verified — 2026-12-16

Do not use this shortcut. A sequence can increase while skipping an hour.
