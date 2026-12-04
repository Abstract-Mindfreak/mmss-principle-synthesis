# MMSS Skill Suite for Hermes Agent

The portable Hermes plugin packages all 30 repository skills as separate, namespaced components. It preserves each skill's companion files, including `ALL_REFERENCES.md`, `DISPATCH.md`, and supporting data. It provides no MCP server, executable code, external-service connection, or Yandex Metrica integration.

## Install from GitHub

Install the plugin subdirectory from the repository, then enable it:

```sh
hermes plugins install Abstract-Mindfreak/mmss-principle-synthesis/plugins/hermes/mmss-skill-suite
hermes plugins enable mmss-skill-suite
```

Hermes asks for confirmation during installation. Plugins are installed disabled by default unless you choose to enable them in the install prompt.

To inspect available skills, run `hermes plugins list`. Portable plugin skills are read-only and namespaced. Invoke a specific skill with its qualified name, for example `mmss-skill-suite:mmss-principle-synthesis`. Hermes loads the full instructions when requested; this package does not force the agent to activate every skill or automatically select a skill for every task.

## Package files

- Plugin source: `plugins/hermes/mmss-skill-suite/`
- ZIP archive: `downloads/hermes/mmss-skill-suite-0.1.0.zip`
- Rebuild after changing repository skills: `python scripts/package_hermes_plugin.py`
- Verify generated files: `python scripts/package_hermes_plugin.py --check`

Source repository: https://github.com/Abstract-Mindfreak/mmss-principle-synthesis
