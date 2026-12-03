# MMSS Skill Suite for Claude

This Claude plugin bundles all 30 skill packages from the MMSS Principle Synthesis repository as separate skills. It preserves each original `SKILL.md` and every companion file in that skill's directory; the skills are not merged into one instruction file.

## Install in Claude chat, desktop, or Cowork

In Claude, open **Plugins** (or **Customize → Plugins** in the older interface), choose **Add → Upload plugin**, and select `mmss-skill-suite-0.1.0.zip`. The plugin is added to the signed-in Claude account. Skill availability depends on the features enabled for that account or organization.

## Use the skills

Claude can select a relevant skill from the plugin when its description matches the task. In Claude Code, plugin skills use the `/mmss-skill-suite:<skill-name>` command namespace. The full skill instructions are loaded when used; skill names and descriptions remain available to Claude for matching.

This plugin contains instruction files only. It does not grant access to Yandex Metrica, websites, or other services. Configure a suitable connector or provide approved source data separately. Review the skills and their sources before enabling them.

Source: https://github.com/Abstract-Mindfreak/mmss-principle-synthesis
