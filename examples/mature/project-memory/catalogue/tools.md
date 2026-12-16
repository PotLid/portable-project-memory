# Tools

## Physical line counter
<!-- knowledge:line-counter -->
- Status — active
- Scope — UTF-8 CSV with one record per line
- Source — [Counter](../../scripts/count_rows.py) and [input check](../journal/2026-12-16_0002_parser-pause.md)
- Verified — 2026-12-16

From the example root, `python3 scripts/count_rows.py fixtures/blank.csv` prints 10 for revision 3. It writes nothing. You can also count by hand. Multiline CSV fields would make this count unreliable.
