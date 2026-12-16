# Optional session integration

Use the agent’s existing project instructions or skill loader when available. For a host that understands [Agent Skills](https://agentskills.io/specification), copy this whole folder as `portable-project-memory` to a supported skills directory. Avoid nesting it inside another folder of the same name. On other hosts use the relevant Markdown prompt directly. If you already have an equivalent integration, keep one owner for each event.

## Lifecycle for any agent

| Moment | Action | Without hooks |
| --- | --- | --- |
| Start, resume or after compaction | Use [RESUME.md](RESUME.md). Default to standard recovery. Quick gives an unverified orientation. Deep follows corrections. | Provide the resume prompt and the approved handoff. |
| Delegate | Give each worker the task, scope, allowed reads and expected evidence. Workers send results to the lead. | Keep a single designated writer. |
| Verified milestone, before a long pause or handoff | Use [CHECKPOINT.md](CHECKPOINT.md) where authorized. Verify the result. | Ask the lead to checkpoint before ending the session. |
| Switch tasks | Save the outgoing task’s changed next step when authorized. Use [TASKS.md](TASKS.md) to locate the incoming assignment. | Provide both task IDs and a scoped summary. |
| On a different machine | Verify the same project and task and open the referenced evidence. | Provide a sanitized transfer summary for unavailable records. |

For a **user-requested** global reminder, add the following once to the host’s editable user guidance. Use the project-specific block in [SETUP.md](SETUP.md) only if requested.

> For substantial work, look for this project’s approved handoff and tracker. Verify the assignment, revision and writer. Read the smallest relevant record. Save verified milestones only where authorized. Workers report evidence to the lead. Preserve privacy and read-only scope.

## One optional example for Codex

[Codex skills](https://developers.openai.com/codex/skills/) can live at `$HOME/.agents/skills/portable-project-memory/SKILL.md`. The user guidance file is `AGENTS.md` under the configured Codex home. Start a fresh session and check that the skill is available. Skip these steps if an existing project-memory setup already handles this.

If the user wants [Codex hooks](https://developers.openai.com/codex/hooks/), merge these reminder entries into the user’s `hooks.json` in the Codex home. Preserve existing entries and avoid duplicates. The default home is `~/.codex` or `%USERPROFILE%\.codex`. A configured `CODEX_HOME` takes precedence.

```json
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {"type":"command","command":"echo For substantive work verify the current project handoff and assignment before continuing.","timeout":3}
        ]
      }
    ],
    "SubagentStart": [
      {
        "hooks": [
          {"type":"command","command":"echo Follow the assigned scope and return evidence to the lead without editing shared memory.","timeout":3}
        ]
      }
    ]
  }
}
```

Review and trust only the intended entries in the host’s hook controls. Verify in a fresh session. These commands print fixed reminders. They never read a transcript, save a checkpoint or initialize a tracker. On hosts that cannot run these events, use the table above. To remove this integration, remove only these reminders and the skill copy you added. Preserve any pre-existing guidance and all project data.
