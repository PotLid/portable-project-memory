# Optional roles for shared work

Use this guide when asked to coordinate agents or when the project already assigns roles. For a small task, work directly. A solo agent can use the normal [resume](RESUME.md) and [checkpoint](CHECKPOINT.md) prompts. If independent review is unavailable, call it a self-check and flag any review requirement that remains open.

Use the host’s model settings and delegation tools. Give routine, checkable work to an available worker. Reserve deeper reasoning for difficult trade-offs and independent review. Role names grant no extra access, permission to send data to another service, or authority to update a tracker. Follow the project’s existing writer and review rules.

## Choose the roles you need

| Role | Read | Return |
| --- | --- | --- |
| **Orchestrator** | Current assignment, project handoff, relevant task pages and constraints | A plan with clear ownership, verified results, unresolved questions and the next check. |
| **Worker** | The assignment, relevant task note and permitted inputs | Changes within the assigned scope, checks actually run, evidence and limits. |
| **Advisor** | One difficult decision, the options and relevant constraints or lessons | A recommendation, rationale and what would change it. Give advice without editing files. |
| **Reviewer** | The acceptance criteria, exact revision or input, and primary evidence | Independent findings with reproduction steps and impact, or what was checked and what remains untested. |

## Delegate a bounded task

The orchestrator keeps decisions that depend on the full conversation. Use an advisor when one decision could change the plan. Give independent workers separate write scopes. If two tasks touch the same files, sequence them. Send only approved, necessary material. Omit credentials, personal paths, customer data and raw transcripts.

Copy this brief into the host’s delegation tool or an approved chat. Include the goal and enough context to proceed without the parent conversation.

```text
Role and task — project, task ID, role, revision or input
Goal — one question or deliverable and how to check it
Scope — allowed reads, allowed changes or read-only, exclusions
Evidence — relevant relative paths or approved excerpts
Return — observations, checks, limitations and the next step
```

## Review and hand off

For independent review, choose someone other than the author. Give the reviewer the criteria and evidence without the author’s verdict. Report missing access instead of guessing. Use this reply format for any delegated role.

```text
Task and revision — identify exactly what you examined
Result — separate observations from advice
Evidence — files, checks run and observed outcomes
Limits — missing inputs, untested claims or conflicts
Next — first useful check or proposed correction
```

The orchestrator checks reports against the current revision. If reports disagree, reproduce the disputed check or mark it unresolved. Recheck results from an older revision before using them.

Only the designated writer saves shared memory. Workers, advisors and reviewers return reports without editing the shared journal, handoff or tracker. If the orchestrator lacks write authority, send a proposal through the approved process or return an unsaved handoff. Keep read-only requests read-only.

Before switching tasks or pausing, use the existing [task handoff](TASKS.md) when authorized. Record verified progress, pending assignments, the expected evidence and the next check. On resume, verify the assignment and look for completed work before delegating again. Keep task status in its tracker. No role files or extra project configuration are required.
