# [Game / system] — mechanics design & playability record
> Developer record only. Use applicable sections; do not turn this template into player UI.
> Version/build/date: [ ] · Mode: design / audit / implementation / balance · Evidence scope: [ ]

## 1. Intent and existing state
- Player audience, target experience, platform/input, session context:
- Approved constraints/non-goals and preserved quality baseline:
- Core loop, as played or intended (situation → perceive → act → resolve → feedback → decision):
- Normal + alternative/failure/exit path:
- Main problem & evidence; causal hypothesis:
- What is not yet known:

## 1a. Player experience lifecycle (select relevant stages)

| Stage (S1–S5) / segment | Intended transition + actual behavior or E0 assumption | Causal hypothesis / alternative | Intervention ID or other repair | Evidence, expected outcome + autonomy guardrail | Status / next action |
|---|---|---|---|---|---|
| | | | | | |
- Define exposure, denominator, window and sample for stage metrics if used; separate observed actions from self-reported motivation.
- Intentional completion, pause/exit/resume, privacy and optional share; mark non-applicable stages with reasons.

## 2. Inventory, classification and selection

| Existing rule / primary state owner | ID / related labels | Status (planned / partial / implemented / verified) | Current source / observation + evidence level | Reuse / repair / retire |
|---|---|---|---|---|
| | | | | |

| Candidate (Mxx / Pxx / project-specific) + responsibility layer | Existing parent/overlap + smallest causal difference | Difficulty / cognitive-load change by segment; tradeoff | Falsifier + quality guardrail | Adopt / reuse / defer / reject + reason |
|---|---|---|---|---|
| | | | | |
- One canonical implementation contract per actual rule; variants add delta tests, system/principle labels add constraints; no duplicate count. Compare a simpler repair; document why a new mechanism is needed.

## 3. Mechanic contract
- Selected implementation recipe ID(s), adapted development instruction / non-applicability reason; project-specific parameter seed and source, integrated scope, quality baseline retained:
- Name/goal/loop; trigger/eligibility; controls:
- Player choices, cost, readable cues and intended outcome:
- State ownership/initial values; transitions, precedence and conflict:
- Feedback (normal, exceptional, failure); recovery/exit/assist:
- Integrity (persistence, reset, RNG, conservation/bounds, performance):
- Parameter table:

| Parameter | Unit / value or range | Basis and bounds | Tuning test |
|---|---|---|---|
| | | | |

## 4. Interaction and escalation
| Pair / rule edge | Synergy or conflict | Expected effect | Invariant / risk / test |
|---|---|---|---|
| | | | |
- Core-loop implementation/integration scope and regression risk:
- Explicit exclusions (and why):
- Unintended solutions to retain / harmful exploits to repair:

## 5. Validation plan and results
| ID / applicable gate | Fixture: build/seed/initial state/input / baseline-candidate | Expected state + units/tolerance/boundaries; falsifier (before test) | Observed result, evidence E0–E4, n, artifact | Status |
|---|---|---|---|---|
| | | | | |
- Build, seed, device/input, representative paths, any test limitations:
- Player-facing copy/interaction QA (if affected): same-screen/state/language baseline vs candidate text count and essential path clicks/waits; actual render/controls, preserved necessary cues or NOT TESTED.
- Target-player observations (or explicitly not tested):
- Qualitative evidence vs proxy metrics vs implementation evidence:

## 6. Findings and action
| Severity / scope | Repro steps & actual vs expected | Confidence/evidence | Recommendation / regression test |
|---|---|---|---|
| | | | |
- Confirmed improvements and preserved behaviors:
- Provisional claims and unresolved decisions:
- Next highest-value test/iteration:
- Release/acceptance conclusion limited to actual evidence (not a universal fun score):
