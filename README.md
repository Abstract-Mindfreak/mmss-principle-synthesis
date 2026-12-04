# MMSS Principle Synthesis

<p align="center"><img src="docs/assets/mmss-icon.svg" width="128" height="128" alt="MMSS"></p>

Evidence-aware architecture synthesis for AI agents.

Create, audit, repair, extend, and transfer modular MMSS architectures from sources, requirements, or existing stacks.

[English](README.md) · [Русский](README.ru.md)

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg) ![Composite skill: 0.3.0](https://img.shields.io/badge/composite-0.3.0-blue.svg) ![Monolithic snapshot: 0.1.5](https://img.shields.io/badge/monolithic-0.1.5-lightgrey.svg) ![Status: experimental](https://img.shields.io/badge/status-experimental-orange.svg) [![Repository validation](https://github.com/Abstract-Mindfreak/mmss-principle-synthesis/actions/workflows/validate.yml/badge.svg)](https://github.com/Abstract-Mindfreak/mmss-principle-synthesis/actions/workflows/validate.yml)

## Overview

MMSS Principle Synthesis is an Agent Skill: an instruction file that helps an AI agent perform structured architecture work. When expanded explicitly, MMSS means **Meta-Meta-Synthesizer Systems**; where no expansion is given, the acronym remains open to interpretation in context.

## Capabilities

- Synthesize from source material, explicit requirements, or a supplied stack.
- Audit, validate, repair, extend, and transfer modular architectures.
- Keep evidence, inferences, requirements, assumptions, and checks distinguishable.
- Return structured JSON by default, while following an explicit output contract.

## Skill editions

| Edition icon | Skill package | Version | Role |
| --- | --- | --- | --- |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-principle-synthesis/mmss-principle-synthesis-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-principle-synthesis`](skills/mmss-principle-synthesis/SKILL.md) | **0.3.0 · primary** | Recommended starting skill; core instructions use two companion reference files. |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-principle-synthesis-monolithic/mmss-principle-synthesis-monolithic-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-principle-synthesis-monolithic`](skills/mmss-principle-synthesis-monolithic/SKILL.md) | **0.1.5 · retained snapshot** | Earlier complete single-file edition, kept separately for users who need that content. |

Start with the **composite v0.3.0 edition**. It is the repository's primary, recommended entry skill and has two required companion files:

| File | Purpose | Raw |
| --- | --- | --- |
| [`SKILL.md`](skills/mmss-principle-synthesis/SKILL.md) | Core instructions and the skill's entry point | [Open raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-principle-synthesis/SKILL.md) |
| [`DISPATCH.md`](skills/mmss-principle-synthesis/DISPATCH.md) | Index of IDs and markers for finding relevant reference sections | [Open raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-principle-synthesis/DISPATCH.md) |
| [`ALL_REFERENCES.md`](skills/mmss-principle-synthesis/ALL_REFERENCES.md) | Full body of reference sections used by the instructions | [Open raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-principle-synthesis/ALL_REFERENCES.md) |

`SKILL.md` is the starting instruction; `DISPATCH.md` helps the agent select material from `ALL_REFERENCES.md`. A chat needs all three files available. `DISPATCH.md` is a documentation index, not an executable loader.

**Monolithic v0.1.5** (`mmss-principle-synthesis-monolithic`) is a retained single-file snapshot of the earlier edition. Choose it when one complete file or that historical content is specifically needed: [README](docs/skills/mmss-principle-synthesis-monolithic/README.md) · [SKILL.md](skills/mmss-principle-synthesis-monolithic/SKILL.md) · [raw SKILL.md](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-principle-synthesis-monolithic/SKILL.md).

The version numbers belong to two different skill IDs, not synchronized builds of one package. The 0.3.0 and 0.1.5 versions are therefore intentionally different. The monolithic copy preserves the v0.1.5 text; only its frontmatter name changed so both packages can be discovered separately.

## Related skills

Twenty-eight related skill packages are available as independent siblings under [`skills/`](skills/).

| Icon SVG | Skill | Role | Raw SKILL.md |
| --- | --- | --- | --- |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-reopen-the-problem/mmss-reopen-the-problem-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-reopen-the-problem`](docs/skills/mmss-reopen-the-problem/README.md) | Reframes familiar problems by separating intent and constraints from inherited forms. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-reopen-the-problem/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-skill-router/mmss-skill-router-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-skill-router`](docs/skills/mmss-skill-router/README.md) | Routes MMSS-specific work to suitable skills. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-skill-router/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-safe-external-task-generator/mmss-safe-external-task-generator-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-safe-external-task-generator`](docs/skills/mmss-safe-external-task-generator/README.md) | Drafts source-limited task handoffs for agents with broader or different context, preserving user intent and marking implementation assumptions for recipient verification. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-safe-external-task-generator/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-integrated-kernel/mmss-integrated-kernel-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-integrated-kernel`](docs/skills/mmss-integrated-kernel/README.md) | Combines MMSS architecture, session compaction, and evidence-aware research mechanisms. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-integrated-kernel/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-domain-specialist-synthesizer/mmss-domain-specialist-synthesizer-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-domain-specialist-synthesizer`](docs/skills/mmss-domain-specialist-synthesizer/README.md) | Builds self-contained MMSS-compatible domain specialist skills. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-domain-specialist-synthesizer/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-schema-guided-agent-bridge/mmss-schema-guided-agent-bridge-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-schema-guided-agent-bridge`](docs/skills/mmss-schema-guided-agent-bridge/README.md) | Connects schemas, routing, and agent architectures. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-schema-guided-agent-bridge/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-mta-delta-architect/mmss-mta-delta-architect-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-mta-delta-architect`](docs/skills/mmss-mta-delta-architect/README.md) | Builds and evolves Meta-Textual Architectures for MMSS. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-mta-delta-architect/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-adaptive-sp-combinator/mmss-adaptive-sp-combinator-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-adaptive-sp-combinator`](docs/skills/mmss-adaptive-sp-combinator/README.md) | Explores and combines skills, systems, properties, and combination methods while preserving MMSS contracts. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-adaptive-sp-combinator/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-metacrystal-variation-generator/mmss-metacrystal-variation-generator-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-metacrystal-variation-generator`](docs/skills/mmss-metacrystal-variation-generator/README.md) | Selects and applies a minimal useful skill combination on demand, or explores distinct variations with templates. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-metacrystal-variation-generator/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-skill-boundary-combinator/mmss-skill-boundary-combinator-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-skill-boundary-combinator`](docs/skills/mmss-skill-boundary-combinator/README.md) | Combines skills while tracking boundaries and MMSS invariants. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-skill-boundary-combinator/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-symmetric-meta-hypergraph-synthesis/mmss-symmetric-meta-hypergraph-synthesis-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-symmetric-meta-hypergraph-synthesis`](docs/skills/mmss-symmetric-meta-hypergraph-synthesis/README.md) | Extracts and combines reusable patterns in symmetric meta-level structures. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-symmetric-meta-hypergraph-synthesis/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-jepa-platonic-meta-unifier/mmss-jepa-platonic-meta-unifier-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-jepa-platonic-meta-unifier`](docs/skills/mmss-jepa-platonic-meta-unifier/README.md) | Unifies robust JEPA–Platonic invariants across MMSS and related architectures. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-jepa-platonic-meta-unifier/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/mmss-adaptive-ux-laws-application/mmss-adaptive-ux-laws-application-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`mmss-adaptive-ux-laws-application`](docs/skills/mmss-adaptive-ux-laws-application/README.md) | Applies Laws of UX sequentially to find issues and propose measurable changes. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/mmss-adaptive-ux-laws-application/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/adaptive-ux-orchestrator/adaptive-ux-orchestrator-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`adaptive-ux-orchestrator`](docs/skills/adaptive-ux-orchestrator/README.md) | Coordinates the UX laws and correction skills in a staged workflow. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/adaptive-ux-orchestrator/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/adaptive-ux-correction-invariant/adaptive-ux-correction-invariant-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`adaptive-ux-correction-invariant`](docs/skills/adaptive-ux-correction-invariant/README.md) | Diagnoses interfaces and proposes minimal UX corrections from stable invariants. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/adaptive-ux-correction-invariant/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/quantum-meta-architect/quantum-meta-architect-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`quantum-meta-architect`](docs/skills/quantum-meta-architect/README.md) | Performs bounded meta-analysis of tasks, architectures, and research methods. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/quantum-meta-architect/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/quantum-hyperloop-research-agent/quantum-hyperloop-research-agent-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`quantum-hyperloop-research-agent`](docs/skills/quantum-hyperloop-research-agent/README.md) | Plans and performs adaptive, evidence-aware research. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/quantum-hyperloop-research-agent/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/adaptive-commercial-specializer/adaptive-commercial-specializer-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`adaptive-commercial-specializer`](docs/skills/adaptive-commercial-specializer/README.md) | Builds practical commercial specializations from available material and constraints. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/adaptive-commercial-specializer/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/data-to-skill/data-to-skill-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`data-to-skill`](docs/skills/data-to-skill/README.md) | Transforms inspectable source material into skills with selectable synthesis operations. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/data-to-skill/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/data-to-skill-transformer/data-to-skill-transformer-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`data-to-skill-transformer`](docs/skills/data-to-skill-transformer/README.md) | Uses a prescriptive seven-step transformation and emits a SKILL.md artifact by default. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/data-to-skill-transformer/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/session-process-logger/session-process-logger-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`session-process-logger`](docs/skills/session-process-logger/README.md) | Creates traceable retrospective logs from session evidence. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/session-process-logger/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/session-to-skill/session-to-skill-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`session-to-skill`](docs/skills/session-to-skill/README.md) | Derives a reusable skill from session material. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/session-to-skill/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/skill-quick-sampler/skill-quick-sampler-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`skill-quick-sampler`](docs/skills/skill-quick-sampler/README.md) | Samples skill catalogues and emits short usage examples. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/skill-quick-sampler/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/action-sufficient-latent-compression/action-sufficient-latent-compression-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`action-sufficient-latent-compression`](docs/skills/action-sufficient-latent-compression/README.md) | Compresses long tool observations while preserving action-relevant information. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/action-sufficient-latent-compression/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/meta-hypergraph-ontology-alchemy/meta-hypergraph-ontology-alchemy-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`meta-hypergraph-ontology-alchemy`](docs/skills/meta-hypergraph-ontology-alchemy/README.md) | Explores ontology alternatives and mirrored meta-level structures. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/meta-hypergraph-ontology-alchemy/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/adaptive-open-skill-synthesizer/adaptive-open-skill-synthesizer-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`adaptive-open-skill-synthesizer`](docs/skills/adaptive-open-skill-synthesizer/README.md) | Creates or reshapes skills around open variables and discovered methods. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/adaptive-open-skill-synthesizer/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/automatic-creativity-flow/automatic-creativity-flow-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`automatic-creativity-flow`](docs/skills/automatic-creativity-flow/README.md) | Creates artifacts through material generation, perspective shifts, and local interventions. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/automatic-creativity-flow/SKILL.md)<br> |
| &nbsp;&nbsp;&nbsp;<img src="docs/skills/animated-svg-icon-composer/animated-svg-icon-composer-icon.svg" width="64" height="64" alt="">&nbsp;&nbsp;&nbsp; | [`animated-svg-icon-composer`](docs/skills/animated-svg-icon-composer/README.md) | Creates self-contained animated SVG icons from semantic descriptions. | <br>[Raw](https://raw.githubusercontent.com/Abstract-Mindfreak/mmss-principle-synthesis/main/skills/animated-svg-icon-composer/SKILL.md)<br> |

## Quick start

Install the composite edition with the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add Abstract-Mindfreak/mmss-principle-synthesis --skill mmss-principle-synthesis
```

To list all skills directly from the remote repository without installing them:

```sh
npx skills add Abstract-Mindfreak/mmss-principle-synthesis --list
```

To list skills from an existing local checkout, run this from the repository root:

```sh
npx skills add . --list
```

The skill provides instructions only. Agent behavior, tools, persistence, and compatibility depend on the host agent.

### Install all skills in Codex

Codex supports plugins that bundle skills as separate components. The [MMSS Skill Suite plugin](downloads/codex/README.md) contains all 30 repository skills, including their companion references. This repository includes a local plugin marketplace at `.agents/plugins/marketplace.json`; open the repository in Codex desktop, restart ChatGPT, then install **MMSS Skill Suite** from the local source in the Plugins directory. Its [source package](plugins/codex/mmss-skill-suite) and [portable ZIP](downloads/codex/mmss-skill-suite-0.1.0.zip) are available for inspection. The plugin is skills-only: it does not connect to Yandex Metrica or other external services.

### Install in Perplexity Computer / Comet

Import the public [MMSS Skill Suite plugin folder](https://github.com/Abstract-Mindfreak/mmss-principle-synthesis/tree/main/plugins/perplexity/mmss-skill-suite) from **Plugins → Add custom → Import plugin from GitHub**, or upload the [plugin ZIP](downloads/perplexity/mmss-skill-suite-0.1.0.zip). It packages all 30 skills and their companion files, with no connectors or external-service access. In a Computer task, type **/** and select **MMSS Skill Suite**; Perplexity loads its enabled skills and can activate relevant ones based on their descriptions. A plan that includes Perplexity Computer is required. See the [installation notes](downloads/perplexity/README.md).

### Install in Hermes Agent

Install the portable [MMSS Skill Suite Hermes plugin](plugins/hermes/mmss-skill-suite) from its repository subdirectory with `hermes plugins install Abstract-Mindfreak/mmss-principle-synthesis/plugins/hermes/mmss-skill-suite`, then enable it with `hermes plugins enable mmss-skill-suite`. A [ZIP archive](downloads/hermes/mmss-skill-suite-0.1.0.zip) is also provided. Hermes exposes plugin skills under names such as `mmss-skill-suite:mmss-principle-synthesis`; request the skill you want explicitly. The package preserves companion files and provides skills only, with no MCP server, executable code, or external-service connection. See the [Hermes installation notes](downloads/hermes/README.md).

### Install in Claude

Download the skill ZIPs and upload them in Claude under **Customize → Skills → Create skill → Upload a skill**. Enable both skills for the UX demonstration: the UX skill refers to the primary skill's contracts.

For a single upload that adds all 30 skills as separate plugin components, use the [MMSS Skill Suite Claude plugin ZIP](downloads/claude/mmss-skill-suite-0.1.0.zip). Its [plugin source](plugins/claude/mmss-skill-suite) remains available for review and rebuilding. The plugin keeps each skill independent; names and descriptions are available to Claude for matching, while full instructions load when used.

| Skill | Version | Claude upload ZIP |
| --- | --- | --- |
| `mmss-principle-synthesis` | 0.3.0 | [Download ZIP](downloads/claude/mmss-principle-synthesis-0.3.0.zip) |
| `mmss-adaptive-ux-laws-application` | 0.1.0 | [Download ZIP](downloads/claude/mmss-adaptive-ux-laws-application-0.1.0.zip) |

Download packages for all 30 repository skills: [English index](downloads/claude/README.md) · [Русский индекс](downloads/claude/README.ru.md).

Each ZIP contains the skill folder at its root and all files from that skill's directory. Claude requires a ZIP upload; a GitHub repository or raw-file URL is not itself an installation. The archive layout and contents are checked locally; an upload to a Claude account has not been tested here. Rebuild the archives and indexes after changing skill files with `python scripts/package_claude_skills.py`.

## Usage examples

Ask an agent to design a module from requirements, audit an existing architecture, or synthesize a system from supplied sources. Small illustrative prompts and expected properties are in [examples](examples/README.md). They are not evaluation results.

## How it works

The skill inspects the supplied foundation, identifies the requested operation and artifact, preserves provenance and uncertainty, constructs only the needed architecture, and reports checks within their actual scope. See [design principles](docs/design-principles.md).

## Output and language behavior

Structured JSON is the default unless the user requests another format. Stable machine-readable identifiers are preserved while human-readable content follows the user's language instructions. The skill's own language policy remains defined in its `SKILL.md`.

## Compatibility

Each package uses the Agent Skills `SKILL.md` convention with YAML frontmatter. The Skills CLI supports repository discovery and skill selection. This repository has not verified installation on individual agent platforms; host-specific behavior can differ. Each skill has a separate documentation page with its own SVG icon, embedded with an HTML `<img>` element; animated source files retain their animation.

## Validation and limitations

The local validator checks repository packaging, skill frontmatter, JSON fixtures, and local file links. GitHub Actions runs the same validator and `git diff --check`; these checks do not assess model outputs or architectural quality. See [evaluation notes](docs/evaluation.md) for the limits of one accompanied experiment.

## Repository structure

| Path | Purpose |
| --- | --- |
| `skills/mmss-principle-synthesis/` | Composite v0.3.0 package: `SKILL.md`, `ALL_REFERENCES.md`, and `DISPATCH.md` |
| `skills/mmss-principle-synthesis-monolithic/SKILL.md` | Monolithic v0.1.5 edition |
| `skills/<skill-name>/SKILL.md` and `docs/skills/<skill-name>/README.md` | Twenty-eight standalone related skill packages |
| `examples/` | Synthetic prompts and expected properties |
| `docs/` | Design principles, evaluation scope, and individual skill READMEs |
| `docs/skills/<skill-name>/` | Individual README and matching SVG icon for each related skill |
| `docs/assets/mmss-icon.svg` | Repository-wide animated MMSS mark |
| `scripts/validate_repository.py` | Local packaging validator |
| `.github/workflows/validate.yml` | Read-only repository validation |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for reproducible reports, checks, and contribution terms.

## Project values

This project is created with the hope that it will help people learn, build useful tools, and share knowledge responsibly.

The author encourages peaceful, constructive uses that respect human dignity.

This statement expresses the author's values and does not add restrictions to the MIT License.

## Author

Created and maintained by Andrey Mundrievskiy, known online as Abstract-Mindfreak.

## License

Released under the [MIT License](LICENSE).
