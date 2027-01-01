<div align="center">
  <img src="assets/icon.svg" alt="Ludic Atlas" width="104">
  <h1>Ludic Atlas · 游艺图谱</h1>
  <p>Design with intent. Build with rigor. Validate through play.</p>
</div>

An evidence-based game design framework for AI agents and independent developers, maintained by **Rhocinda**.

Ludic Atlas helps diagnose the core gameplay loop, select and deduplicate mechanics, specify implementable rules, and verify outcomes. It is not a list of features to add to every game.

## Quick start

- In an Agent Skills environment, install the whole directory as `game-mechanics-design`, keeping `SKILL.md`, `references/`, `assets/` and `scripts/` together.
- In other environments, ask the agent to read [SKILL.md](SKILL.md) and load relevant reference files.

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

The first public version (v1.4.1) includes English and Chinese materials; some detailed reference sections are in Chinese. The stable Skill identifier is unchanged.

## Validation and contribution

Run:

```sh
python3 scripts/check_catalogue.py --self-test
```

This checks IDs, categories, recipe fields, local links and rejection of intentionally broken catalogue inputs. It does not test game engines or human enjoyment. Use the validation guide to establish the appropriate evidence for each actual project. Private case identifiers and source records are not distributed.

For contributions, propose a causal distinction from existing entries, overlap mapping, applicability/non-applicability, concrete counterexample and evidence status. Keep stable IDs and avoid count inflation. Learn more in [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits and license

Thanks to [Gogna (@gognaa)](https://x.com/gognaa) for the original twenty game mechanics cards, and to the other references in [credits](references/credits.md). The project contains independently written adaptations and extensions, not the original cards, third-party skill transcriptions or game assets.

[MIT License](LICENSE) — Rhocinda, 2027. It applies to authorized original project contributions, not third-party works referenced in the documentation.

---

## 中文简介

游艺图谱是一套面向 AI 开发智能体和独立游戏开发者的游戏机制设计与可玩性审计方法。

先诊断体验断点，盘点并复用已有规则，再选择最少需要的干预。原始 20 条模式与 25 个扩展条目全部保留稳定编号；衍生机制、系统架构和质量约束不重复计为独立玩法。按项目建立参数、反例、真实输入验证及证据等级。

规范是下限，不是验收标准。**游戏机制负责创造有价值的复杂性；玩家界面消除不必要的复杂性。**
