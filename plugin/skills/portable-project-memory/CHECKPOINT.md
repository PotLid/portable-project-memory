# Save a project checkpoint

## Quick handoff

For a chat transfer, a read-only request or unavailable storage, skip all writes and return the following summary. Use only available evidence. Exclude credentials, private paths, customer data, transcripts and raw logs from every handoff and saved file.

```text
Save status — unsaved, proposed, partial, unchanged or saved
Project and task — project, objective, assignment, revision or input
Result — what changed, what was actually checked and where
Limits — unchecked claims, missing evidence and local-only dependencies
Locator — approved relative entry point or missing access
Next — first useful check or action
```

**Changing machines or checkouts?** Add the following transfer details to the summary. Use “unknown” for anything you cannot inspect.

- Required files and revisions — task page, relevant journal record, source inputs and any missing evidence.
- Environment — required tools and versions, setup prerequisites, known gaps and available alternatives.
- Local changes — uncommitted or ignored paths, whether a patch is needed and what the recipient can actually access.
- Receiving check — the first result to reproduce and the expected signal.

Share only approved excerpts or files. No automatic copying, execution or synchronization.

Stop here for a quick handoff. An attachment grants no permission to act.

## Save when authorized

Confirm the project, current changes, assignment, revision and approved writer. Use the project’s existing system. Respect Beads instructions including `.beads/PRIME.md`, wrappers, version, actor, role and worktree mapping. A checkpoint never implicitly authorizes tracker edits, commits, sync, new storage or configuration changes. When the designated writer is unavailable, return a proposal. For [delegated work](ROLES.md), the lead verifies reports against the current revision and marks unresolved work as pending. Only the designated writer saves shared records.

For a portable project, identify a unique marked context and read the latest evidence for the task. Compare it with current work. Stop on ambiguity or an unresolved partial checkpoint. Preserve other assignments. Follow existing locks and conditional writes. Avoid redirected paths and recheck the starting files before writing.

### Current layout

Use `project-memory/CONTEXT.md` beginning with `<!-- portable-project-memory:v4 -->`.

1. At a pause, update changed handoff fields only. Keep Latest pointing to the newest saved event. At a verified milestone, write the record first.
2. Use `project-memory/journal/YYYY-MM-DD_NNNN_slug.md` with the date in the project’s journal time zone (UTC for new stores), next four-digit sequence for that day from `0001` and lowercase alphanumeric words joined by hyphens. Check for later dates, conflicting numbers and duplicate IDs first. Use a stable ID for the task, revision and milestone. Start with a lowercase letter or digit. Use only lowercase letters, digits, dots, underscores and hyphens.
3. Create the file exclusively. Begin with a meaningful `# Title` and one separate `<!-- event:stable-id -->` line before the first section. Under `## Evidence` give the task, date, revision, observed result and sources. Use revision plus a code-formatted path for historical evidence. Under `## Decision and limits` record rationale, uncertainty and next check. Link corrections from new records. Never rewrite history.
4. Reuse an identical event on retry. If interrupted, reconcile the pending record against live evidence before completing a missing update. Never move Latest backwards. Stop on conflicting evidence or concurrent changes. Record reusable knowledge only where useful.
5. Publish the context last. Preserve headings, update Verified with the actual verification date and keep `## Latest` to one link such as `[Parser check](journal/2026-12-16_0002_parser-check.md)`. Skip unchanged content, including dates.

### Recover interrupted saves

Compare the proposed record, journal, task and context with the live evidence. If the record is identical, reuse its ID and complete only missing updates. If a sequence collides, identify both paths and preserve both copies. Only the authorized writer may renumber a verified unpublished draft to the next free number or reconstruct a truncated unpublished draft from verified evidence. Keep its event ID and update its links before publishing. Preserve the original until the repair is verified.

Never rewrite published history. If publication, content or ownership is uncertain, stop and report both paths and the pending work for owner resolution. Recheck the newest record and every affected link before reporting success.

### Preserve a task across switches

Use [task handoffs](TASKS.md) for overlapping assignments or on request. Before changing the global context from A to B, save A’s changed pause details in `project-memory/tasks/<ID>.md`. If this is unavailable or unapproved, keep A intact and give the user the unsaved handoff. Never copy a project-managed task queue.

Use an approved, case-exact portable ID of up to 100 ASCII letters and digits with single internal hyphens or underscores. Avoid device names, private IDs and case collisions. Start a task page with `<!-- portable-project-memory:task-v1 -->`. Include `## Task` with the ID and the same seven handoff sections as the context (Project through Next). Under `## Latest` link the newest record for this task with `[Evidence](../journal/...)` or write `None` if no record exists. Keep within 300 words.

Add `<!-- task:ID -->` below the event marker in new task records. Write record, task page and indexes before publishing the context. Global Latest always links to the newest project event, even if it concerns a different task. Use `## Task` in the shared context to name the active assignment when helpful. Keep the other task pages intact.

### Update optional indexes before publishing the context

For requested or existing [indexes](INDEXES.md), write changed pages first. Keep `knowledge/INDEX.md` linked once to each existing `../decisions.md`, `../lessons.md`, `../preferences.md` and `../references.md`. Use `catalogue/INDEX.md` for `tools.md` and `fixtures.md` in the catalogue folder. Link each present page once. Include prerequisites, expected results, side effects, verification date and limitations. Reference approved fixtures in place. Never execute a stored command by default.

Preserve unrelated files and report name conflicts. Skip empty pages and indexes. Each index links back once to `../CONTEXT.md`. Under `## Resources` in the context, link each active index once. Keep Latest separate. Recheck coverage and backlinks on retry.

For knowledge that changes over time, follow the optional [entry format](INDEXES.md#keep-reusable-knowledge-current). Preserve the original ID, scope and source. Only change verification dates after checking the underlying claim. Write a replacement first, then mark the old entry superseded and name its replacement. Retire advice with no successor as deprecated. Leave unmarked notes alone unless requested.

### Existing v2 layout

For `CONTEXT_INDEX.md` or `project-memory/CONTEXT_INDEX.md` marked `<!-- portable-project-memory:v2 -->`, follow its adjacent `memory/README.md`. Keep the original `memory/journal/records/YYYY-MM-DD_slug.md` names and event format. Check indexed and unindexed records on retry. Write the immutable record, update relevant topics and indexes newest first, then the context last. Preserve existing paths and markers.

## Confirm the result

Reopen the saved state. Check the latest entry, affected links, unique event ID, correct task and 300-word context limit. Run the project validator where available. Report partial writes explicitly. Return the summary above and claim cross-machine access only if verified.
