# Beads for project memory

[Beads](https://github.com/gastownhall/beads) supplies the `bd` command. Install it once per environment using [INSTALL.md](INSTALL.md) if needed and requested. A CLI on PATH does not identify a project or grant a role.

## Existing project

1. Start at the selected project. Read its storage and writer rules, including `.beads/PRIME.md` if present. Check the main checkout, linked worktrees, any parent store, redirects and relevant configuration overrides. Confirm the expected workspace and version **before opening a store**. Never auto-upgrade, initialize a replacement or choose a higher role.
2. Use the approved wrapper when required. `bdrev` and `kb` are examples of project-specific assignment and journal tools. Standard Beads does not supply them. Get their version, installation location and permission model from the project owner. If a required tool or binding is missing, report exactly what is unavailable and return an unsaved proposal. Do not bypass the writer.
3. For a compatible, authorized plain CLI workflow, run the following in the project. Compare the repository, project ID, database path, backend and redirects with the intended workspace. Verify your actor, assignment and writer separately. Stop scoped reads on any mismatch.

```sh
bd --readonly --sandbox context --json
bd --readonly --sandbox where --json
```

Use only the assigned issue, for example `bd --readonly --sandbox show demo-123 --json` with the real ID. Use `bd --readonly --sandbox recall portable-project-memory` only for a known pointer. A read-only run can still create local metadata. The sandbox option disables automatic pushes and does not turn a remote backend into a local one.

## New private tracker, only if requested

For a **new personal Git repository you maintain**, use an embedded-capable build in its primary checkout. Check the working changes and `bd init --help`. Verify no tracker, inherited routing, configured sync remote, linked workspace or pre-existing Beads role applies. For an existing or team project, use its agreed setup instead. [Worktree guidance](https://github.com/gastownhall/beads/blob/v1.4.0/docs/reference/worktrees.md).

```sh
bd init --stealth --skip-agents --skip-hooks --non-interactive --role=maintainer
bd --readonly --sandbox context --json
bd --readonly --sandbox where --json
git status --short
```

This creates `.beads/` in the project and selects the local Beads maintainer role. Stealth changes Git’s local excludes and config. It can also adjust earlier ignore entries and create user-level settings. Check the diff. The skip flags avoid installing agent integrations and Git hooks. Never repeat initialization in a linked checkout.

On supported builds the default Dolt engine is embedded at `.beads/embeddeddolt/`. A separate server or `dolt` executable is unnecessary for that path. Expect `dolt_mode` to be `embedded` and no unexpected redirect.

**Server mode only.** Use the project’s server. [Beads 1.4.0](https://github.com/gastownhall/beads/releases/tag/v1.4.0) requires both the external server and CLI to be Dolt 2.6.0 or newer. If a local CLI is required, choose the approved [Dolt release](https://github.com/dolthub/dolt/releases) and platform archive. Verify its SHA-256 against the release asset digest, extract the executable to a user-owned bin directory and check `dolt version`. The Beads installers do not install Dolt or launch a server.

## Keep the records reachable

Keep task state in Beads and evidence in the designated journal. If Beads handles tasks only and project files are allowed, [SETUP.md](SETUP.md) can create `project-memory/CONTEXT.md`. Preserve an existing v2 entry at `CONTEXT_INDEX.md` or `project-memory/CONTEXT_INDEX.md`.

Only an authorized writer may add a locator. Verify key ownership and read the existing value first. A lookup error does not prove absence. Skip identical values. A named write replaces its previous value. Adapt the key and relative path to the approved store.

```sh
bd --sandbox remember "Start at project-memory/CONTEXT.md and verify the current assignment." --key portable-project-memory
bd --readonly --sandbox recall portable-project-memory
```

Before handing off, have the next agent confirm access to both the intended Beads workspace and a referenced record. Local-only databases and ignored files do not travel with a fresh clone. Use an approved transfer process. Do not bundle a live database with this kit.
