# Physical line counter

From the example root, `python3 scripts/count_rows.py fixtures/blank.csv` uses the [counter](../../scripts/count_rows.py) to read UTF-8 text and print the number of lines. It writes nothing. The [2026-12-16 check](../journal/2026-12-16_0002_parser-pause.md) returned 10 for revision 3. You can also count by hand. Multiline CSV fields would make this count unreliable.
