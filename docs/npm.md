# Portable Project Memory

[![Latest release](https://img.shields.io/github/v/release/PotLid/portable-project-memory?label=release&color=13796b)](https://github.com/PotLid/portable-project-memory/releases/latest)

[![npm version](https://img.shields.io/npm/v/portable-project-memory?color=15776a)](https://www.npmjs.com/package/portable-project-memory)

Give another coding agent enough evidence to continue a task. Store a short Markdown context and a journal in your project or transfer a summary between chats.

```sh
npm install --save-dev portable-project-memory
```

The package contains the plugin and its standalone skill. It has no dependencies or install scripts. It does not modify your agent settings, create memory files or install Beads.

## Use the files

- **Antigravity** — Run `agy plugin install ./node_modules/portable-project-memory` from the directory where npm installed the package.
- **Codex or Claude Code** — Copy the entire `node_modules/portable-project-memory/skills/portable-project-memory` folder into `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code. The installed path should end with `portable-project-memory/SKILL.md`. Refresh that copy after npm updates.
- **Any chat** — Attach `CHECKPOINT.md` from the same skill folder. Ask for a pasteable handoff with no writes. In another chat, attach `RESUME.md` and the handoff, then ask the agent to verify the result against the current files.

## Try the skill

> Use portable-project-memory to preview this project’s existing memory workflow. Show me where a checkpoint would go. Make no changes.

For ongoing memory, ask the agent to set up a journal and save a verified milestone. A new project starts with `project-memory/CONTEXT.md` and one record in `project-memory/journal/`.

The agent can add `decisions.md`, `lessons.md`, `preferences.md` and `references.md` beside the context as useful knowledge accumulates. Ask for either [optional index](https://github.com/PotLid/portable-project-memory/blob/main/plugin/skills/portable-project-memory/INDEXES.md) when needed. The knowledge index links to those pages in place. The tools and fixtures catalogue records reusable commands, inputs and expected results. Open **Resources** in `CONTEXT.md` to find them.

> Index our saved lessons and catalogue the blank-row fixture. Leave the fixture in place.

Projects with `CONTEXT_INDEX.md` keep their existing indexes without migration. See [how project knowledge grows](https://github.com/PotLid/portable-project-memory#how-project-knowledge-grows) for examples.

Choose **quick** for an unverified summary from the current context, **standard** for a normal verified resume, or **deep** for a focused history of decisions and corrections. [Lifecycle metadata](https://github.com/PotLid/portable-project-memory/blob/main/plugin/skills/portable-project-memory/INDEXES.md#keep-reusable-knowledge-current) lets you mark advice active, superseded or deprecated.

Switching tasks? Use `TASKS.md` to preserve the outgoing task’s next step without moving the project journal. For another machine, ask for a transfer summary covering required files, tool versions, uncommitted changes and what to verify first. [Try both examples](https://github.com/PotLid/portable-project-memory/blob/main/examples/README.md).

For multi-agent work, [ROLES.md](https://github.com/PotLid/portable-project-memory/blob/main/plugin/skills/portable-project-memory/ROLES.md) includes assignment and reply templates for an orchestrator, worker, advisor and independent reviewer. The host selects models. Only the designated writer saves shared memory. Solo use needs no configuration.

[Project and installation guide](https://github.com/PotLid/portable-project-memory#readme) · [Release downloads](https://github.com/PotLid/portable-project-memory/releases/latest) · [MIT license](https://github.com/PotLid/portable-project-memory/blob/main/LICENSE)
