# MMSS Skill Suite for Codex

This skills-only plugin packages all 30 repository skills as separate components. Each `SKILL.md` and its companion files are preserved, including `ALL_REFERENCES.md`, `DISPATCH.md`, and supporting data files. The plugin does not contain an MCP server, external tools, or a Yandex Metrica connection.

## Install in Codex

The repository includes a repo-scoped local marketplace at `.agents/plugins/marketplace.json`. To install the plugin in the Codex desktop app:

1. Open this repository as a project in Codex.
2. Restart the ChatGPT desktop app so it discovers the repo marketplace.
3. Open the Plugins directory, select the local repository marketplace, and install **MMSS Skill Suite**.

The portable ZIP for review and supported archive-based workflows is `downloads/codex/mmss-skill-suite-0.1.0.zip`; the local marketplace is the documented installation route for Codex desktop.

Codex can select relevant skills by their names and descriptions; full instructions are loaded when used. Installation does not grant access to external services or project data. Provide an authorized connector or source data separately when a task requires it.

Rebuild the plugin after changing repository skills with `python scripts/package_codex_plugin.py`.

Source repository: https://github.com/Abstract-Mindfreak/mmss-principle-synthesis
