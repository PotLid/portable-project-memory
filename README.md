<img src="plugin/assets/logo.svg" alt="" width="84" align="right">

# Portable Project Memory

[![Latest release](https://img.shields.io/github/v/release/PotLid/portable-project-memory?label=release&color=13796b)](https://github.com/PotLid/portable-project-memory/releases/latest)
[![Build and tests](https://github.com/PotLid/portable-project-memory/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/PotLid/portable-project-memory/actions/workflows/verify.yml)
[![License](https://img.shields.io/github/license/PotLid/portable-project-memory?color=394876)](LICENSE)

Pick up a task in another chat, agent or checkout. A short Markdown handoff captures what changed, what was verified and what to check next.

[**Download plugin**](https://github.com/PotLid/portable-project-memory/releases/latest/download/portable-project-memory-plugin.zip) · [**Download standalone skill**](https://github.com/PotLid/portable-project-memory/releases/latest/download/portable-project-memory-skill.zip) · [npm](https://www.npmjs.com/package/portable-project-memory) · [Checksums](https://github.com/PotLid/portable-project-memory/releases/latest/download/SHA256SUMS)

## Try it in two chats

1. In the first chat, paste or attach [CHECKPOINT.md](plugin/skills/portable-project-memory/CHECKPOINT.md). Ask **“Give me a handoff for the empty-row bug. Make no changes.”**
2. In the second chat, provide the summary, [RESUME.md](plugin/skills/portable-project-memory/RESUME.md) and any approved evidence. Ask **“Verify this handoff against the current project. What should I check next?”**

For example, the first agent reports that a parser kept all 10 rows in fixture A. If the second agent can only see fixture B, it should flag that result as unverified and ask for fixture A.

This works without installation. You choose what to transfer. The kit never syncs project data.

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

The agent writes each journal record first, then updates the short context. A stale link reveals an interrupted save. Topic pages appear only when needed. Existing `CONTEXT_INDEX.md` layouts keep working without migration.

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

[Testing and release versioning](docs/RELEASING.md) · [MIT license](LICENSE)
