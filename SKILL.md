---
name: game-mechanics-design
description: Design, implement, improve and audit original game mechanics, core loops, agency, challenge, feedback, progression, replayability and systemic interactions. Use for game concepts, mechanism selection and deduplication, level/economy design, balancing, playable prototypes, playtesting, onboarding, immersion, voluntary return/sharing and game QA (游戏性评估、玩法迭代、核心循环、机制组合、手感调优、游戏难度、实机验收). Provides 20 source-indexed and 25 extended design entries, implementation contracts and evidence-based acceptance. Not for unrelated UI-only or art-only tasks.
---

# Ludic Atlas — Game Mechanics Design

Design for the intended player experience, not feature count. **Specifications define the floor, not the acceptance standard.** Working code, beautiful art, narrative volume, scores and engagement metrics do not prove fun. Preserve approved design, accessibility, input, genre, platform, art/physics/export fidelity and engineering constraints. Use original implementations; named games are analytical examples, not templates for copying content, characters, assets, levels or music. A game without variable rewards, combat, scoring or failure can be excellent.

## Resources — read only what the task needs

- [Lifecycle](references/player-experience-lifecycle.md): diagnose attraction, activation, immersion, voluntary return and sharing; read for journey-level work.
- [Taxonomy](references/pattern-taxonomy.md): read before selection or audit; classify and deduplicate M/P IDs. The 45 entries are not 45 independent mechanics.
- [Source patterns](references/mechanics-catalogue.md): M01–M20; when to use, reject and test.
- [Portfolio patterns](references/portfolio-patterns.md): P01–P25; core candidates, systems, variants and principles. Read matching IDs.
- [Recipes](references/implementation-recipes.md): code-ready contracts, tunable parameters and counterexamples (not universal acceptance standards). Jump directly to selected `### Mxx` / `### Pxx` sections rather than loading the entire file.
- [Systems](references/system-design.md): selection, coupling, resource balance, progression, pacing, accessibility.
- [Validation](references/validation.md): state contracts, experimental design, evidence, tests, player-facing copy and interaction QA.
- [Illustrative case studies](references/case-studies.md): fictional design fixtures; do not treat them as evidence of implementation or player enjoyment. Inspect authorized current project sources to establish actual evidence.
- [Credits](references/credits.md): provenance, source and version boundaries, image permission status. Do not redistribute unlicensed cards or third-party packs.
- [Audit template](assets/design-audit-template.md): use only relevant sections for durable developer records.
- [Consistency checker](scripts/check_catalogue.py): for catalogue maintenance, run `python3 scripts/check_catalogue.py --self-test`. Structural checks are not game tests.

## Choose work mode

- **Design:** compare 2–3 genuinely different interventions when useful; specify chosen rules and tests. Do not implement unless asked.
- **Audit:** inspect authoritative docs, actual code and playable version; compare intended and observed behavior. Prioritize the core bottleneck.
- **Implementation:** build a complete input→rule→feedback→recovery slice, integrate existing state/save/input/accessibility, preserve approved quality; no disconnected buttons, stubs or hard-coded demonstrations.
- **Balance/QA:** compare versions, scenarios or cohorts using comparable starting conditions; test edge cases. Do not claim readiness from static review, simulation or one successful run.

## Workflow

### 1. Establish intent and the loop

Determine audience, platform/input, desired experience, player goal, core verbs, meaningful decisions, feedback, failure/recovery if applicable, progression horizon and non-goals. Label consequential assumptions; ask only if they block a sound decision.

Trace **situation → perceive options → act → resolve → receive feedback → next decision/exit**: normal route and a novice, alternate, failure or exit route. For relaxed/creative play, use exploration, expression or iteration; do not invent enemies, streaks or timers.

Follow experience → design → engineering → evidence. Select relevant lifecycle stages (S1–S5); intentional completion, stopping or no sharing may be success. Six taxonomy responsibilities (goal, core mechanic, derivative, system/design, recipe, validation) are not six required features.

### 2. Diagnose before adding

Name the bottleneck, observed behavior (or E0 assumption), target transition, probable cause, competing explanation and falsifying evidence. A UI, usability or performance repair may be sufficient.

Inventory existing, partial, proposed and verified rules against current evidence. For each candidate, ask what changes with other conditions fixed: action, information, cost, outcome or decision? Consult taxonomy; use one implementation/state owner for overlapping rules, link derivatives/support as labels, and test distinct changes rather than double-counting. Choose the smallest useful intervention.

Record benefit, tradeoff, uncertainty, dependencies, counterplay, difficulty (motor, cognitive, time/resources) by player segment, simpler alternative and cost. Check novice, expert, accessibility and optimizer paths. Reject empty clicks, arbitrary difficulty, inflated numbers, coercive engagement and grind. Do not assert a portfolio proposal was implemented or enjoyed; consult source evidence.

### 3. Model interoperable rules

Define visible rules, state ownership, transitions, exceptions, inputs and event/resolve order. Separate reusable laws from encounter scripts. Let capabilities unlock multiple uses; retain legitimate unexpected solutions unless they breach an explicit invariant. For interacting rules check conflicts, amplification, dominant policies, starvation, deadlocks, bounds and counterplay.

### 4. Specify and implement

Use selected recipes; adapt to the real project. Define trigger, eligibility, player action, timing/cost, state transition, feedback, failure/exit, persistence/reset, parameter units/bounds/source/owner and tests. Instantiate recipe counterexamples as concrete fixtures, expected output, tolerances and falsifiers. Configure tunables; define logical/input clocks, testing RNG policy and persistence where relevant. Seed values are hypotheses, not standards.

Teach by practice and readable feedback. Use suitable visual/audio/haptic cues, calibration, remapping or assist options; not color, tiny text or audio alone. Preserve responsive input, deliberate or reversible decisions, pause/exit and fair outcomes. No deceptive near misses, paid random rewards, manipulative countdowns or pressure.

**Player-visible design:** use clear action labels, in-world cues and actual results instead of explanatory text. Keep mechanics IDs, architecture, debug logs, technical names and QA reports in developer artifacts. Remove repeated headings, decorative labels and unnecessary explanations; don't expose backend steps or add meaningless confirmation/wait. Preserve essential rules, choices, risks, accessibility, story, consent and recovery instructions. When an external copy-QA skill (such as `product-copy-qa`) is available, run it on the real interface; otherwise apply the copy/interaction gate in validation.md.

### 5. Validate behavior and experience

Define fixtures, versions, acceptable outcomes, units/bounds/tolerances, comparator, falsifiers and guardrails before tuning. For randomness separate replay and distribution; for solving distinguish witness, proof and unknown. Specify segment/exposure/denominator/window for metrics when applicable; never optimize return/share/dwell independent of player value.

Run relevant correctness tests and actual input-driven play if possible, including normal, alternative, failure, restart/save, device/input, accessibility and interaction regressions. Review real rendered screens and dynamic states; use source strings and screenshots only as supporting evidence. Instrument minimally and privately. Compare baseline/candidate with identical scope. Record build, seed/scenario, device, expected/actual result, counts/variability, traces if available, severity, next action. Use E0–E4 per claim; distinguish AI observation from human playtest. Unrun tests are NOT TESTED; no invented experience evidence or universal fun score.

### 6. Hand off and iterate

Fix blockers/unfairness before secondary rewards. Prioritize impact, confidence and effort. Retest joint interactions and approved quality floors. Deliver decision/implemented change, proof, open risks and next action first. Keep detailed design, parameter and test records in the developer artifact; do not force irrelevant template sections.

Attribution and scope: credits.md. The public v1.4.2 English-first documentation retains the stable M/P IDs and design contracts, with fictional examples instead of private project evidence. English is canonical; Chinese mirrors are supplementary. No game runtime or representative player verification is implied.
