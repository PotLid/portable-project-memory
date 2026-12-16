# Sampling decisions

## Count available readings
<!-- knowledge:count-readings -->
- Status — superseded
- Scope — Weather parser, hourly imported files
- Source — [Original approach](../brief.md#earlier-assumption)
- Verified — 2026-12-15
- Replaced by — preserve-slots

Counting nonblank readings was sufficient for a summary. It loses the position of a missing observation.

## Preserve hourly slots
<!-- knowledge:preserve-slots -->
- Status — active
- Scope — Weather parser, hourly fixture A revision 3
- Source — [PARSER-17 brief](../brief.md) and [input check](journal/2026-12-16_0002_parser-pause.md)
- Verified — 2026-12-16

Keep each empty line as a time slot. Otherwise hour 05 moves into slot four. Reconsider this rule for irregular sampling.
