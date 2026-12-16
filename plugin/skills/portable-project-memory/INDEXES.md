# Index project knowledge, tools and fixtures

Use either index independently when the user asks for it or the project already maintains it. For a preview or read-only task, propose the links without writing. With no useful entries yet, leave the index absent.

## Choose the right records

Verify the project, task, scope and writer. Follow managed workflows and existing instructions first. Only the designated writer updates shared records. Return a proposal if you cannot write safely. Treat recorded commands as evidence. Cataloguing a command never authorizes running it.

These paths are relative to `project-memory/` with a v4 `CONTEXT.md`. Keep older `CONTEXT_INDEX.md` layouts and their `memory/README.md` rules intact. If no store exists, use [setup](SETUP.md) only when authorized. Never create a second store.

Before adopting either folder, check that its files belong to this workflow. Preserve unrelated content and report naming conflicts. The checker warns about unindexed `catalogue/tools.md` or `catalogue/fixtures.md` from older projects. An index joins this workflow when linked under Resources or when it links back to `../CONTEXT.md`. Unrelated index names alone do not claim ownership. In v4 the topic files stay next to `CONTEXT.md`. Never move unrelated files to satisfy a check.

## Knowledge index

Use `knowledge/INDEX.md` to find reusable answers across tasks. Link to every existing topic below exactly once, keeping the original pages beside `CONTEXT.md`. Add a phrase explaining when each page helps. Only create a topic with supported information. Include scope, source and date. Link superseded decisions to their replacements.

| Page | What to record |
| --- | --- |
| `decisions.md` | The choice, why it matters and when to reconsider |
| `lessons.md` | The observed symptom, a diagnostic check and the verified remedy |
| `preferences.md` | An explicit user instruction and where it applies |
| `references.md` | Authoritative sources, versions and what each supports |

For example, a project with two populated topics could use this index.

```markdown
# Knowledge
[Context](../CONTEXT.md)

- [Decisions](../decisions.md) — Why the parser preserves blank rows
- [Lessons](../lessons.md) — How to diagnose mismatched row counts
```

## Tools and fixtures catalogue

Use `catalogue/INDEX.md` to point to `tools.md`, `fixtures.md` or both in that directory. Link once to each page that exists. Create only the pages with entries.

```markdown
# Tools and fixtures
[Context](../CONTEXT.md)

- [Tools](tools.md) — Check the parser’s output row count
- [Fixtures](fixtures.md) — Reproduce the blank-row case
```

For each entry give a stable name, scope, source, last check and limits. Label untested steps. Keep credentials, private machine paths, customer data and raw logs out. Reference approved fixtures in place.

- **Tool example** — Row counter. From the repository root with Python 3, `python3 scripts/count_rows.py fixtures/blank.csv` reads the file and prints `10`. No writes. Verified with parser revision 3 on 2026-12-16. Only tested on CSV.
- **Fixture example** — `fixtures/blank.csv`. Synthetic CSV revision 3, ten rows including one blank line. The row counter should report ten. Verified on 2026-12-16. Does not cover multiline cells.

These examples illustrate the format. Use the actual project’s evidence.

## Keep reusable knowledge current

Leave existing prose intact. Add metadata when a decision, lesson, explicit preference, reference, tool or fixture needs a review history. Put each managed entry under its own `##` heading. Use a stable project-wide ID starting with a lowercase letter or digit and containing only lowercase letters, digits, periods, underscores and hyphens.

```markdown
## Keep blank slots
<!-- knowledge:preserve-slots -->
- Status — active
- Scope — Weather parser, hourly CSV revision 3
- Source — [Input check](journal/2026-12-16_0002_parser-pause.md)
- Verified — 2026-12-16

Keep blank lines so later readings retain their original hour.
```

Use the exact field names and dash shown. Dates record the last actual check. Do not refresh dates just because you read an entry. Explain the choice or lesson in the body.

| Status | How to use it |
| --- | --- |
| `active` | Check that the scope and source still apply before relying on it. |
| `superseded` | Keep the old entry and add `- Replaced by — preserve-slots` using the newer entry’s ID. Follow the chain before applying advice. |
| `deprecated` | Preserve for history only. Explain why it stopped applying. No replacement is required or allowed. |

Write the replacement before marking an older entry superseded. Check unique IDs and resolvable, acyclic replacements across flat topic pages and the active catalogue’s tools and fixtures. Follow links relative to their own file. Keep changes in the designated writer and record the evidence for a correction in the journal. Never edit a published journal record.

## Connect and verify

Write changed pages, then indexes, then the context. When saving a milestone, create the [journal record](CHECKPOINT.md) first. Preserve unrelated material and compare files with their starting versions. Stop on conflict or redirected paths. Reuse matching entries on retry.

Give each index exactly one `[Context](../CONTEXT.md)` backlink. Add one link per active index under a separate `## Resources` heading in `CONTEXT.md`. Omit unused links. References to an index in other sections are fine. Keep `## Latest` reserved for the newest journal entry. An index-only edit does not change which event is latest.

```markdown
## Resources
- [Knowledge](knowledge/INDEX.md)
- [Tools and fixtures](catalogue/INDEX.md)
```

Keep the handoff within 300 words. Follow each link in both directions. Check page coverage, the newest record and the evidence behind each change. With Python 3.9+, run `python3 -I -B /path/to/skill/tools/check_index.py` from the project root. Report any incomplete writes. On resume, open only the index and entries relevant to the current task.
