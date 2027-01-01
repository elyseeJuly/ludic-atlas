<div align="center">
  <img src="assets/icon.svg" alt="Ludic Atlas" width="104">
  <h1>Ludic Atlas</h1>
  <p>Design with intent. Build with rigor. Validate through play.</p>
</div>

English | [简体中文](zh-CN/README.md)

An evidence-oriented game design framework for AI agents and independent developers, maintained by **Rhocinda**.

Ludic Atlas helps diagnose the core gameplay loop, select and deduplicate mechanics, specify implementable rules, and verify outcomes. It is not a list of features to add to every game.

## Quick start

- In an Agent Skills environment, clone or install the whole directory as `game-mechanics-design` (matching the stable Skill ID in `SKILL.md`), keeping `SKILL.md`, `references/`, `assets/` and `scripts/` together. For example:

```sh
git clone https://github.com/elyseeJuly/ludic-atlas.git ~/.codex/skills/game-mechanics-design
```

  Adjust the target parent path to match your Agent Skills client (for example `.claude/skills/game-mechanics-design` or your workspace skills folder).
- In other environments, ask the agent to read [SKILL.md](SKILL.md) and load only the relevant reference files.

Try: “Audit my game's core loop. Identify the most important friction, reuse existing mechanics, propose one meaningful change, and define tests. Do not change code yet.”

## Framework

| Resource | Purpose |
|---|---|
| [Experience lifecycle](references/player-experience-lifecycle.md) | Attraction, activation, immersion, voluntary return and sharing |
| [20 source-indexed patterns](references/mechanics-catalogue.md) | M01–M20, attributed principles, use/avoid conditions |
| [25 extension patterns](references/portfolio-patterns.md) | P01–P25: 10 core candidates, 6 systems, 3 derivatives, 6 principles |
| [Taxonomy](references/pattern-taxonomy.md) | Classification, causal distinctions and deduplication |
| [45 implementation recipes](references/implementation-recipes.md) | Adaptable contracts, parameters, counterexamples and proposed validation |
| [Composition](references/system-design.md) | Coupling, balance, progress, pacing and constraints |
| [Validation](references/validation.md) | E0–E4 evidence, rule tests and player-facing copy/interaction QA |
| [Case studies](references/case-studies.md) | Fictional design exercises, not runtime results |
| [Audit template](assets/design-audit-template.md) | Reusable developer record |

**45 entries are not 45 independent mechanics.** The central workflow is experience → design → engineering → evidence. A UI, usability or performance repair can be the right answer rather than a new rule.

The canonical documentation is in English (v1.4.2). Chinese mirrors of the taxonomy, portfolio patterns and implementation recipes are available under [zh-CN](zh-CN/README.md); the stable skill identifier remains `game-mechanics-design`.

## Validation and contribution

Run (use `python` on Windows if `python3` is not aliased):

```sh
python3 scripts/check_catalogue.py --self-test
```

This checks IDs, roles, recipe fields, localization parity, local links and rejection of intentionally broken catalogue inputs. It does not test game engines or human enjoyment. Use the validation guide to establish the appropriate evidence for each actual project. Private case identifiers and source records are not distributed.

For contributions, propose a causal distinction from existing entries, overlap mapping, applicability/non-applicability, concrete counterexample and evidence status. Keep stable IDs and avoid count inflation. Learn more in [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits and license

Thanks to [Gogna (@gognaa)](https://x.com/gognaa) for the original twenty game mechanics cards, and to the other references in [credits](references/credits.md). The project contains independently written adaptations and extensions, not the original cards, third-party skill transcriptions or game assets.

[MIT License](LICENSE) — Rhocinda, 2027. It applies to authorized original project contributions, not third-party works referenced in the documentation.
