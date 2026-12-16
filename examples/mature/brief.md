# Weather parser acceptance checks

## Earlier assumption

On 2026-12-15 we counted only the readings present in each import. The revision 3 request added a requirement to preserve time slots even when the reading is missing.

## Revision 3

Fixture A revision 3 is a synthetic, headerless CSV. Each nonblank line contains an hour and a temperature in degrees Celsius.

- **PARSER-17** — Keep ten slots. A blank fourth line means a missing reading for hour 04. Hour 05 must remain in slot five.
- **SORT-6** — Check whether the hours on nonblank lines already increase from top to bottom. Report the order without changing the file.
