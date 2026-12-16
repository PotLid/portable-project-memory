# Changelog

## 4.4.0 (2026-12-16)

- Use [ROLES.md](https://github.com/PotLid/portable-project-memory/blob/v4.4.0/plugin/skills/portable-project-memory/ROLES.md) to coordinate an orchestrator, workers, an advisor and an independent reviewer. The host controls delegation and model selection.
- Copy the assignment and reply templates to share only the evidence each role needs. Keep pending work in the existing task handoff and use a single authorized writer.
- [Try the read-only walkthrough](https://github.com/PotLid/portable-project-memory/blob/v4.4.0/examples/README.md#try-a-read-only-team-handoff). Solo workflows keep the same two-file setup. No migration, extra dependencies or role configuration required.

## 4.3.0 (2026-12-16)

- Ask for quick orientation, a standard verified resume, or a deep review of decisions and corrections. Standard remains the default.
- Add optional scope, source, verification date and lifecycle status to knowledge, tools and fixtures. The read-only checker flags duplicate IDs, unresolved replacements and cycles.
- [Try the examples](https://github.com/PotLid/portable-project-memory/blob/v4.3.0/examples/README.md). Existing notes need no migration. New projects still start with two Markdown files.
- [Installation and checksums](https://github.com/PotLid/portable-project-memory/blob/v4.3.0/docs/INSTALL.md) · [npm](https://www.npmjs.com/package/portable-project-memory)

## 4.2.0 (2026-12-16)

- Keep a separate next step and evidence link per task without duplicating the tracker or moving the project’s Latest pointer.
- Check task IDs, missing or stale records and incomplete task pages. Single-task projects can still start with two files.
- List the approved inputs, tools, uncommitted work and verification gaps for the receiving machine. [Try the examples](https://github.com/PotLid/portable-project-memory/blob/v4.2.0/examples/README.md).

## 4.1.1 (2026-12-16)

- Recognize indexes by project links, allow contextual links outside Resources and flag misplaced v4 topic pages.
- Ignore fenced event examples, warn about placeholder words in prose and report both paths in journal collisions.
- Cache directory listings per validation run. Document recovery of interrupted writes and a UTC default for new stores.
- Automate version bumps and changelog drafts. Check the standalone skill, plugin ZIP and npm tarball against the same source and publish with provenance.

## 4.1.0 (2026-12-16)

### Index project knowledge, tools and fixtures

The two-file setup stays the same. Ask for either feature when you have something to add.

- The knowledge index links to existing decisions, lessons, preferences and references without moving them.
- The catalogue records how to use tools and where to find fixtures. Start with either page and add the other when useful.
- Open **Resources** in `CONTEXT.md` to find these indexes. The validator checks coverage, backlinks and broken links separately from the latest journal entry.

[See the examples](https://github.com/PotLid/portable-project-memory/blob/v4.1.0/plugin/skills/portable-project-memory/INDEXES.md). Existing v4 projects and older indexed layouts need no migration.

### Install

Choose **portable-project-memory-plugin.zip** for plugin hosts, **portable-project-memory-skill.zip** for standalone skills or individual prompts, or `npm install --save-dev portable-project-memory@4.1.0`. Verify ZIP downloads against **SHA256SUMS**.

[Quick start](https://github.com/PotLid/portable-project-memory/blob/v4.1.0/README.md) · [npm setup](https://github.com/PotLid/portable-project-memory/blob/v4.1.0/docs/npm.md) · [MIT license](https://github.com/PotLid/portable-project-memory/blob/v4.1.0/LICENSE)
