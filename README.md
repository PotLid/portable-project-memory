<img src="plugin/assets/logo.svg" alt="" width="84" align="right">

# Portable Project Memory

[![Latest release](https://img.shields.io/github/v/release/PotLid/portable-project-memory?label=release&color=13796b)](https://github.com/PotLid/portable-project-memory/releases/latest)
[![npm version](https://img.shields.io/npm/v/portable-project-memory?color=15776a)](https://www.npmjs.com/package/portable-project-memory)
[![Build and tests](https://github.com/PotLid/portable-project-memory/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/PotLid/portable-project-memory/actions/workflows/verify.yml)
[![License](https://img.shields.io/github/license/PotLid/portable-project-memory?color=394876)](LICENSE)

Pick up a task in another chat, agent or checkout. A short Markdown handoff captures what changed, what was verified and what to check next.

[**Download plugin**](https://github.com/PotLid/portable-project-memory/releases/latest/download/portable-project-memory-plugin.zip) · [**Download standalone skill**](https://github.com/PotLid/portable-project-memory/releases/latest/download/portable-project-memory-skill.zip) · [npm](https://www.npmjs.com/package/portable-project-memory) · [Checksums](https://github.com/PotLid/portable-project-memory/releases/latest/download/SHA256SUMS)

## Try it in two chats

1. In the first chat, paste or attach [CHECKPOINT.md](plugin/skills/portable-project-memory/CHECKPOINT.md). Ask **“Give me a handoff for the empty-row bug. Make no changes.”**
2. In the second chat, provide the summary, [RESUME.md](plugin/skills/portable-project-memory/RESUME.md) and any approved evidence. Ask **“Verify this handoff against the current project. What should I check next?”**

For example, the first agent reports that a parser kept all 10 rows in fixture A. If the second agent can only see fixture B, it should flag that result as unverified and ask for fixture A.

This works without installation. You choose what to transfer. The kit never syncs project data.

## Choose a recovery depth

Ask for a mode in plain language. The [resume prompt](plugin/skills/portable-project-memory/RESUME.md) works without a shell.

| Mode | Example request | What the agent reads |
| --- | --- | --- |
| Quick | “Quick summary of where we left off.” | The current handoff only, with claims labeled unverified. |
| Standard (default) | “Resume PARSER-17 and verify the next step.” | Context, the assigned task, relevant indexes and one or two records checked against your project. |
| Deep | “Why did the empty-row decision change?” | Standard recovery plus the sources and corrections needed to explain the change. |

## Keep ongoing notes

Attach [SETUP.md](plugin/skills/portable-project-memory/SETUP.md) or use the installed skill.

> Set up project memory here. Reuse this project’s existing workflow. If none exists, create the Markdown files and verify them.

A new project starts with two files.

```text
project-memory/
├── CONTEXT.md
└── journal/
    └── 2026-12-16_0001_setup.md
```

Start with `CONTEXT.md` to see the current task and next check. Follow its **Latest** link to the evidence in `journal/`. The agent writes each record before updating the link, so a newer record can reveal an interrupted save.

## Switch tasks or machines

> Save my progress on PARSER-17 before switching to SORT-6. Include what another machine needs to verify the result.

The agent can save `project-memory/tasks/PARSER-17.md` with its own next step and most recent evidence. If SORT-6 adds a record, the shared **Latest** link advances. PARSER-17 keeps its own place. Ask to resume PARSER-17 and the agent checks that page against the current project. Beads or your existing tracker still owns task status.

For another machine, the handoff lists required files and tools, uncommitted changes, missing inputs and the first check to repeat. You choose what to share. Try the [two-file and multi-task examples](examples/README.md) or read [TASKS.md](plugin/skills/portable-project-memory/TASKS.md).

## Work with other agents

Use [ROLES.md](plugin/skills/portable-project-memory/ROLES.md) for optional delegation briefs and handoffs. The **orchestrator** coordinates and verifies work. A **worker** handles a scoped task, an **advisor** answers a specific design question, and a **reviewer** checks the evidence independently.

> Coordinate PARSER-17. Ask a worker to check the input and a different agent to review it. Report what remains unverified. Make no changes.

The host chooses which models to use. Only the project’s designated writer updates shared memory. Solo use needs no extra files or setup. [Try the example](examples/README.md).

## How project knowledge grows

When a finding will help with future tasks, the agent can add a page beside `CONTEXT.md`. Each entry includes its scope, source and date. For the empty-row bug, the notes might look like this.

| Optional page | What belongs there | Example |
| --- | --- | --- |
| `decisions.md` | A choice and its rationale | Preserve empty rows because downstream reports use the original row numbers. |
| `lessons.md` | A symptom and a useful check | If row counts differ, check whether the parser skips blank lines. |
| `preferences.md` | An explicit user instruction | “Always include before-and-after row counts in parser reviews.” |
| `references.md` | Where to find reusable evidence | The parser specification that defines an empty row. |

For advice that changes, add [optional lifecycle metadata](plugin/skills/portable-project-memory/INDEXES.md#keep-reusable-knowledge-current). Record the scope, evidence, verification date and status. An **active** entry is a candidate for reuse. A **superseded** entry points to its successor. A **deprecated** entry stays available as history. Existing notes need no changes. [Follow an example decision from its original rule to its replacement](examples/mature/project-memory/decisions.md).

### Optional indexes

Ask for either index when you have something worth finding again. You can also attach [INDEXES.md](plugin/skills/portable-project-memory/INDEXES.md) directly.

> Index the decisions and lessons we’ve already saved. Catalogue fixture A and the row-count command. Don’t run the command or copy the fixture.

- **Knowledge index** — `project-memory/knowledge/INDEX.md` links to the topic pages above. The pages stay in place.
- **Tools and fixtures catalogue** — `project-memory/catalogue/INDEX.md` links to `tools.md`, `fixtures.md` or both in that folder. A tool entry records how to run it, prerequisites and side effects. A fixture entry records where to find the input and what result to expect.

On resume, follow **Resources** in `CONTEXT.md` to the relevant index. **Latest** still points to the newest journal entry. Start with just the pages you need. No placeholders are required.

### Existing indexed projects

Projects created with the [v2/v3 layout](https://github.com/PotLid/portable-project-memory/blob/v3.0.0/SETUP.md#L23-L42) keep their indexes without migration. Open `CONTEXT_INDEX.md` and follow the relevant `INDEX.md` under `memory/`.

- `journal/` lists dated records, newest first.
- `knowledge/` separates decisions, lessons and explicit user rules.
- `catalogue/` lists reusable fixtures and tools.
- `references/` points to supporting sources.

`memory/README.md` explains how to maintain those indexes. New projects start with two files and can add topics and indexes independently.

## Install once

Pick one route. [Installation and verification](docs/INSTALL.md) includes Windows and offline steps.

| Host | How to start |
| --- | --- |
| Codex | `codex plugin marketplace add PotLid/portable-project-memory` then `codex plugin add portable-project-memory@potlid` |
| Antigravity | Extract the plugin ZIP into `ppm` and run `agy plugin install ./ppm` |
| Claude Code | Extract the standalone skill into `~/.claude/skills/` |
| npm | `npm install --save-dev portable-project-memory` then [select your host](docs/npm.md) |
| Other agents | Use the [skill folder](plugin/skills/portable-project-memory) or paste one prompt |

[Beads](plugin/skills/portable-project-memory/BEADS.md) is optional. Its [installers](plugin/skills/portable-project-memory/INSTALL.md) support offline archives and direct downloads without administrator access. [Lifecycle reminders](plugin/skills/portable-project-memory/LIFECYCLE.md) are opt-in.

[Changelog](CHANGELOG.md) · [Testing and release versioning](docs/RELEASING.md) · [MIT license](LICENSE)
