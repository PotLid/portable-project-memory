# Set up project memory

For a preview, inspect only. Report what you would use and where it lives. Without project access, give an unsaved proposal. Setup alone never installs software, enables hooks, edits instructions, initializes a tracker or publishes notes.

## Find the right home

1. Verify the project, active task, approved writer and revision or input. In Git, check the actual root, worktree, branch or detached HEAD and relevant changes. Respect subproject scope and repositories without a first commit. The kit’s location does not select the project.
2. Read applicable instructions and storage policy. Reuse existing journals and generated views through their approved writer. If access is missing, return a proposal. Never create a parallel archive.
3. For Beads, read any `.beads/PRIME.md`. Check the assigned actor, role, wrapper, CLI version and worktree mapping before scoped reads. If Beads owns tasks alone, use the existing notes system or the files below where permitted. See `BEADS.md` if available.
4. Look for one marked handoff. Use `project-memory/CONTEXT.md` for v4. Older kits use `CONTEXT_INDEX.md` at the root or inside `project-memory/` with the first line `<!-- portable-project-memory:v2 -->`. Preserve those layouts and their `memory/README.md`. Never migrate on setup. Stop on conflicting layouts or uncertain ownership.
5. For a new plain project, use an unused `project-memory/` directory. Respect an existing unrelated directory. Keep UTF-8 files within the project and avoid redirected or symlinked targets. Inspect interrupted setups before repairing them. An unchanged repeat makes zero edits.

## Create two files

One designated lead writes. Workers return findings. Use exclusive creation, the existing lock or conditional writes and a final comparison with what you read. On a conflict, report partial progress. Omit credentials, customer data, private machine paths, transcripts and raw logs.

**First, write a journal record.** Use `project-memory/journal/YYYY-MM-DD_NNNN_slug.md`. Use the journal’s established time zone (UTC for a new project) for file dates and verification dates. Choose the next four-digit sequence for that date starting at `0001`. Use lowercase words or digits joined by single hyphens. Sort by date and sequence. Stop if a later date already exists. The example dates and results below are illustrative. Replace them with verified facts.

```markdown
# Set up parser handoffs
<!-- event:parser-17-initial-setup -->

## Evidence
On 2026-12-16, task parser-17 used fixture revision 3. The brief requires empty rows to be preserved.

## Decision and limits
Use local Markdown. Other checkouts have no confirmed access. Next, run the empty-row fixture.
```

Use a unique, repeatable ID derived from task, revision and milestone. Start with a lowercase letter or digit. Other allowed characters are `.`, `_` and `-`. Keep the event marker on its own line between the title and `## Evidence`. Fenced examples never supply an ID. Keep published records immutable. On retry, reuse an identical event. Resolve conflicting evidence before saving. Record historical source locations as a revision and a code-formatted path. Reserve file links for paths that should still resolve.

**Then publish the handoff.** Write `project-memory/CONTEXT.md` last. Keep the first line, headings, a real ISO verification date and a single relative link in Latest. Keep the entire file within 300 words. Label unknowns explicitly.

```markdown
<!-- portable-project-memory:v4 -->
# Project handoff

## Project
Weather parser

## Verified
2026-12-16

## Scope
Task parser-17, fixture revision 3, local checkout only.

## Objective
Preserve empty rows.

## Result
Checked the requirement in the fixture brief. No parser run yet.

## Open
Other checkouts may lack the fixture.

## Next
Run the empty-row fixture and compare row counts.

## Latest
[Setup](journal/2026-12-16_0001_setup.md)
```

Create `decisions.md`, `lessons.md`, `preferences.md` or `references.md` beside the handoff only when there is useful, supported material. Include scope, source and date. Record only explicit preferences. Keep status in the task tracker.

### Optional task handoffs

Start with the two files above. When a second assignment could displace an unfinished one, preserve the first task with [TASKS.md](TASKS.md) before switching. Keep one journal. Use a marker such as `<!-- task:PARSER-17 -->` below the event ID on new records for that task. An unmarked task file belongs to its existing owner. Follow the project’s own task tracker when one exists.

### Optional indexes

Keep the two-file default. When requested and populated, add either [index](INDEXES.md) independently. `knowledge/INDEX.md` links once to each existing topic above, such as `[Lessons](../lessons.md)`. `catalogue/INDEX.md` links once to each populated `tools.md` or `fixtures.md` in its folder. Record prerequisites, expected results, side effects and evidence. Never run a command just to catalogue it.

Each index links back once with `[Context](../CONTEXT.md)`. Add one link per active index under `## Resources` in `CONTEXT.md`, separate from Latest. Use `[Knowledge](knowledge/INDEX.md)` or `[Tools and fixtures](catalogue/INDEX.md)` as applicable. Keep topic pages in place. Preserve unrelated files and report name conflicts. Verify the links in both directions.

## Verify and hand off

Read the context from scratch. Follow Latest and compare it with the newest journal filename, including same-day entries. Confirm unique event IDs and numbers, headings, dates, links, word limit and privacy. If Python 3.9+ and a trusted kit are available, run `python3 -I -B /path/to/skill/tools/check_index.py` at the project root. Manual checks suffice without Python. Check access separately from another checkout when possible.

Only if requested, add the following reminder once to the project’s editable agent instructions. Use the real entry point. Preserve other instructions and any equivalent reminder. For managed stores use their approved lookup. Never write through an alias.

```markdown
<!-- project-memory:start -->
On resume, read project-memory/CONTEXT.md and compare Latest to the newest journal entry. Verify the current assignment and evidence. Only the designated writer saves authorized checkpoints.
<!-- project-memory:end -->
```

To verify a marked reminder, append `--startup AGENTS.md` to the checker command, substituting the actual file. Report what changed, verification limits and a one-line resume request using the real entry point.
