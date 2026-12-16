# Portable Project Memory · v3

Give another agent enough context to pick up your task and check the evidence. Unzip the kit outside the project. Attach **one prompt** from the table or paste its text. Name the project and task in your request.

| Goal | Prompt | Message to send |
| --- | --- | --- |
| Quick handoff | [CHECKPOINT.md](CHECKPOINT.md) | Give me a handoff I can paste into another chat. Make no changes. |
| Continue here or elsewhere | [RESUME.md](RESUME.md) | Resume from this handoff. Verify it against the project and tell me what to check next. |
| Set up ongoing memory | [SETUP.md](SETUP.md) | Set up project memory. Reuse the existing system, or create and verify the Markdown layout if none exists. |
| Save progress | [CHECKPOINT.md](CHECKPOINT.md) | Save this milestone where permitted. Include a short transfer summary. |

For a preview, ask for a read-only inspection. A new full Markdown setup creates **13 files** including indexes and topic pages. Existing v2 projects need no migration. A quick handoff creates no files.

Markdown works offline without Git, a shell, Python, hooks or Beads. The ZIP contains the workflow. Transfer approved project records separately or paste the handoff into the next session. Verify that the receiving agent can open the evidence.

## Optional integrations

- **Beads** — [Locate or install the CLI](INSTALL.md) without a package manager or admin rights. Then [verify the project and backend](BEADS.md). Nothing installs automatically.
- **Agent Skills** — Use the whole `portable-project-memory` folder with [SKILL.md](SKILL.md) at its root on [compatible hosts](https://agentskills.io/specification).
- **Reminders** — [Lifecycle setup](LIFECYCLE.md) includes manual steps and an optional Codex hook example.
