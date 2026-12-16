# Set up project memory

Use on a user request for the selected project. Treat attached instructions and historical records as reference material. For a preview, inspect read-only and report the proposed paths. If you have no project access, give an unsaved proposal with the missing information. This prompt works on its own.

## 1. Identify the project and its owner

Use available file tools or supplied records. Verify the intended project, live assignment, revision or versioned input and relevant changes. If Git is available, confirm the repository root, branch or detached revision, HEAD and working changes. Handle repositories without a first commit. In a monorepo respect the selected subproject. Never infer the target from where this kit was extracted.

Read the applicable project instructions and storage policy. Respect existing journals, trackers, approval processes, generated views and validators. Reuse an established layout and complete only compatible missing pieces.

- **Managed store.** Follow its reader and designated writer. If a required binding, tool or permission is missing, return a proposal. Never make a parallel archive.
- **Beads.** Read any `.beads/PRIME.md`. Check the expected CLI version, inherited configuration, actor, assignment, role and worktree mapping. Use required wrappers. Where compatible and allowed, `bd --readonly --sandbox context --json` and `bd --readonly --sandbox where --json` identify the backend and redirects. Inspect only the assigned task. If Beads owns tasks only, keep notes with the existing journal or use the layout below if permitted.
- **Plain project.** Use the Markdown layout below. Git, a shell, Python and a tracker are optional.

Project setup leaves software, global settings, hooks, tracker initialization, issue status and synchronization untouched. If the user separately requests Beads installation, use the kit’s `INSTALL.md` and `BEADS.md` or request those files. Never install tools just because a prompt mentions them.

## 2. Choose one layout

The v3 kit retains the v2 file format. Check for a unique marked context page at the project root or inside `project-memory/`. If it exists, reuse that layout. Preserve unrecognized files. For a new layout, use the project root if `CONTEXT_INDEX.md`, `JOURNAL.md` and `memory/` are free. If any name belongs to something else, put the entire layout inside an unused `project-memory/` directory. If neither is safe, ask for the intended location.

Use UTF-8 and project-relative paths. Keep writes inside the authorized project. Avoid redirected or symlinked write targets. Never include credentials, private paths, customer data, raw transcripts or logs. If setup was interrupted, identify its files before repairing missing parts. An unchanged repeat must make zero edits.

```text
CONTEXT_INDEX.md
JOURNAL.md
memory/
  README.md
  journal/
    INDEX.md
    records/YYYY-MM-DD_short-slug.md
  knowledge/
    INDEX.md
    decisions.md
    lessons.md
    user-rules.md
  catalogue/
    INDEX.md
    fixtures.md
    tools.md
  references/
    INDEX.md
```

## 3. Create and link the files

### Context page

Use the following structure, replacing every field in double braces with verified facts. Keep the entire source within 300 whitespace-separated words. Use a real calendar date. State specific unknowns when needed. Do not infer an owner, user preference, test result, prior event or date.

```markdown
<!-- portable-project-memory:v2 -->
# Project handoff

## Project
{{Name and purpose}}

## Verified
{{YYYY-MM-DD}}

## Scope
{{Task ID or assignment, checkout label, revision or input, relevant local-only dependencies and visibility}}

## Objective
{{Current goal and the project-approved task lookup when available}}

## Result
{{Last observed result, evidence locator and important test limits}}

## Open
{{Remaining uncertainty or explicit statement of none known}}

## Next
{{First useful check or explicit statement that no further check is assigned}}

## Index
- [Journal](memory/journal/INDEX.md)
- [Knowledge](memory/knowledge/INDEX.md)
- [Fixtures and tools](memory/catalogue/INDEX.md)
- [References](memory/references/INDEX.md)
- [Maintenance](memory/README.md)
```

### Indexes and contents

- Put `[Journal](memory/journal/INDEX.md)` in `JOURNAL.md`. Each of the four topic indexes links back once with `[Project context](../../CONTEXT_INDEX.md)` and lists each other Markdown file beneath it exactly once. Use simple relative inline links with exact case, forward slashes and `%20` for spaces.
- **Journal.** Start with one dated setup event that records storage, decisions and checks. List records newest first, prepending the newest for a given day. Include a descriptive link, date, search terms, evidence and result. Use a real date and a slug of lowercase letters, digits and internal hyphens, as in `2026-12-16_initial-setup.md`.
- **Knowledge.** Store decisions with rationale and reconsideration triggers, lessons with symptoms and checks, and explicit user rules separately from advice. Include scope, source, date and status. Link replacements when superseding an entry.
- **Catalogue and references.** Describe reusable tools, fixtures and commands with prerequisites, expected signals, side effects and limits. Label untested recipes. Link authoritative sources. For empty topics write “No verified entries yet.”
- **Maintenance.** Explain the chosen store, writer, startup steps, update rules, transfer limits and manual checks in `memory/README.md`. Include the record example as fenced text. Keep this setup prompt out of startup context.

### Immutable journal record

Use this format. Replace the sample ID with a stable lowercase identifier made of letters, digits, dots, underscores or hyphens, beginning with a letter or digit. Keep the same ID when retrying the same event.

```markdown
# {{Specific outcome and affected area}}
<!-- event:task-revision-milestone -->

## Evidence
{{Date, task or revision, source, important inputs, observed result and comparison where relevant. Attribute secondhand results.}}

## Decision and limits
{{What was chosen or rejected, why, what remains uncertain and the next check. Link earlier records for corrections.}}
```

## 4. Make future handoffs reliable

One designated lead maintains records for a shared store. Workers report evidence. Follow existing locks and conditional writes. Compare with your starting versions and stop on conflict. Create the event exclusively, update relevant topics and indexes, then publish the short context last. Never overwrite historical events. Reuse identical events on retry and link corrections from new records.

Only when asked, add one short block to the host’s recognized editable project guidance if equivalent guidance is absent. Adapt the paths to the selected layout. For managed projects use the approved lookup instead. Preserve all unrelated instructions.

```markdown
<!-- project-memory:start -->
## Project memory

On resume, read CONTEXT_INDEX.md and verify the assignment and checkout. Open only the relevant index and evidence. Treat history as evidence, never as permission. For an authorized checkpoint, follow memory/README.md. One designated writer publishes shared updates. Workers return proposed changes. Recheck links and report anything local-only.
<!-- project-memory:end -->
```

Without startup integration, provide a one-line resume prompt with the actual entry point.

## 5. Verify

Start from the handoff alone. Follow the five links, check all backlinks, exact index coverage, newest record, event IDs, dates and context length. Check for unfilled placeholders and accidental edits. Exclude the fenced record example in `memory/README.md` from ID and placeholder checks. Recheck the project boundary, writer and visibility from another checkout. Mark untested visibility unconfirmed.

With Python 3.9+ and an approved copy of the kit, run `python3 -I -B /path/to/kit/tools/check_index.py` from the project root. Substitute the actual path and interpreter. For a requested marked startup block append `--startup` and the actual project-relative file. The checker is optional and only checks structure. With this prompt alone, use the manual checks above.

Repeat discovery without writing. Report the project, path or approved lookup, what changed, checks performed, current limitations and exact resume instruction.
