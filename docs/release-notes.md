## Two files to start, one skill across agents

- New projects start with a short context page and a single journal record. Topic pages are optional. Existing v2 layouts used by the v3 kit stay in place.
- A stale Latest link now fails validation, even for a second checkpoint on the same day. Missing historical source files produce warnings. Shared Codex and Claude instructions can use a direct alias or matching startup blocks.
- The plugin and standalone skill use the same Markdown prompts. Quick chat handoffs still require no setup. Beads stays optional, with checksum-verified offline and online installation.
- Stable versions now follow [Semantic Versioning](https://github.com/PotLid/portable-project-memory/blob/v4.0.0/docs/RELEASING.md).

## Choose one download

Use **portable-project-memory-plugin.zip** for Agent Plugins clients. Extract it into its own directory. Use **portable-project-memory-skill.zip** for standalone Agent Skills or to attach individual prompts. Verify your download against **SHA256SUMS**.

You can also install the plugin files as a development dependency with `npm install --save-dev portable-project-memory@4.0.0`. See [npm setup](https://github.com/PotLid/portable-project-memory/blob/v4.0.0/docs/npm.md) to load the skill in an agent.

[Quick start and install instructions](https://github.com/PotLid/portable-project-memory/blob/v4.0.0/README.md) · [MIT license](https://github.com/PotLid/portable-project-memory/blob/v4.0.0/LICENSE)
