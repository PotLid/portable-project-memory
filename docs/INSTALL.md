# Install and verify

[The latest release](https://github.com/PotLid/portable-project-memory/releases/latest) includes two ZIPs built from the same prompts. Install one. If you already have equivalent project memory instructions, keep a single writer and avoid duplicate reminders.

## Verify a download

Download your ZIP and `SHA256SUMS` from the same release. For offline use, transfer both through an approved channel. Compare the SHA-256 for the exact filename before extraction. Stop on a mismatch.

| Platform | Example for the plugin ZIP |
| --- | --- |
| macOS | `shasum -a 256 portable-project-memory-plugin.zip` |
| Linux | `sha256sum portable-project-memory-plugin.zip` |
| Windows PowerShell | `Get-FileHash .\portable-project-memory-plugin.zip -Algorithm SHA256` |

For the standalone skill use `portable-project-memory-skill.zip` instead.

## Codex

With a [plugin-capable Codex CLI](https://developers.openai.com/plugins/build/plugins), add the repository marketplace and install the plugin. Skip the first command if the marketplace is already present.

```sh
codex plugin marketplace add PotLid/portable-project-memory
codex plugin add portable-project-memory@potlid
codex plugin list --marketplace potlid --json
```

For offline use, copy the standalone skill’s `portable-project-memory` folder into `$HOME/.agents/skills/`. Open a new session. Confirm that the skill appears once.

## Antigravity

Extract the plugin ZIP into a new folder named `ppm`. Confirm that `ppm/plugin.json` exists. From its parent, run the [Antigravity CLI](https://antigravity.google/docs/build-plugins/).

```sh
agy plugin validate ./ppm --strict
agy plugin install ./ppm
agy plugin list
```

Expect one skill. The optional reminders in the guide are not installed by default.

## Claude Code and other skills hosts

Extract the skill ZIP into a fresh temporary directory. Copy the entire `portable-project-memory` folder to your host’s skills directory. [Claude Code](https://code.claude.com/docs/en/skills) uses `~/.claude/skills/` for personal skills. On Windows the resulting path is `$HOME\.claude\skills\portable-project-memory\SKILL.md`. Avoid a second nested folder. Check `/skills` in Claude Code.

## Test without saving

> Use portable-project-memory to preview the current project’s memory setup. Name the approved entry point or the two proposed files. Make no changes.

To check a saved Markdown project, run `python3 -I -B /path/to/portable-project-memory/tools/check_index.py` from the project root. On Windows use `py -3` in place of `python3`. The checker requires Python 3.9+. It checks structure, never the truth of the recorded results.

## Upgrades and removal

Keep older `CONTEXT_INDEX.md` files in place. Replace only the installed skill or plugin using its host’s controls. To uninstall, remove that integration and only the reminders you added. Leave project notes, tracker databases and other agent instructions intact.
