# MMSS Skill Suite for Perplexity Computer

This portable Agent Plugin bundles all 30 repository skills as separate components, with each skill's companion files preserved. It has no connectors or external-service access.

## Import from GitHub

In Perplexity Computer, open **Plugins → Add custom → Import plugin from GitHub** and paste the public plugin folder URL:

<https://github.com/Abstract-Mindfreak/mmss-principle-synthesis/tree/main/plugins/perplexity/mmss-skill-suite>

Check that all 30 skills appear in the plugin before confirming. You can also upload the ZIP under **Plugins → Add custom → Upload plugin or skill**:

mmss-skill-suite-0.1.0.zip

After installation, select **MMSS Skill Suite** with **/** in a Computer task. Perplexity loads the plugin's enabled skills for that task and may activate individual skills automatically when their descriptions match. You can disable individual skills on the plugin page without uninstalling the suite. A plan that includes Perplexity Computer is required.

## Package files

- Plugin source: plugins/perplexity/mmss-skill-suite/
- ZIP archive: downloads/perplexity/mmss-skill-suite-0.1.0.zip
- Rebuild after changing repository skills: python scripts/package_perplexity_plugin.py
- Verify generated files and Perplexity package limits: python scripts/package_perplexity_plugin.py --check

Source repository: https://github.com/Abstract-Mindfreak/mmss-principle-synthesis
