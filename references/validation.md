# Engineering, tuning and playability validation

Use this guide when implementing, improving or auditing a live game. Tests establish behavior; actual player experience requires observation. No fixed universal fun-score or mandatory percentage threshold.

## Mechanic contract

For each distinct selected rule/contract (including non-mechanic repair as appropriate) write:
1. Intended player experience, affected loop, target audience, explicit non-goals. Existing rule and evidence, taxonomy role/parent, causal discriminator, immediate/downstream difficulty and cognitive-load impact. Reuse one owner for overlapping IDs.
2. Player-visible conditions/options, input/control, clues/cues; signal cost, success/failure and available alternatives.
3. State variables and owner; initial state; legal transitions (guard, action, result, next state; exit/recovery).
4. Rule precedence and overlap: attempt vs session vs permanent progress, simultaneous events, timestamps, RNG, idempotence, stack/cooldown/scope.
5. Feedback channels and synchronization; accessible equivalent; skip/pause/exit; failure interpretation.
6. Config parameters (name, unit, initial hypothesis, bounds, reason, evidence required; actual tuned value separate).
7. Interfaces with existing systems, save/load and version compatibility; performance expectations and rollback.
8. Acceptance test scenarios (normal, edge, failure, repeated loop, cross-mechanism interaction, accessibility, exploit/opportunity, regression).

State example for a timed action: Ready → Anticipating → Active → Recovery → Ready. Define pause/resume/interrupt behavior and precise time boundaries. Use logical game time for simulation and input/event timestamps for timing metrics; do not assume 60 FPS. Separate state resolution from visual animation; animations and effects communicate validated game state, rather than awarding state because a display event happened. Reset and save semantics must be deliberate.

For economy or item effects use atomic transactions, semantic event IDs and a ledger; a retry must not copy pending rewards into saved stock. For networked systems use appropriate authority and synchronization, not client-only trusted validation. For procedural or random mechanics use reproducible seeds plus generator version, RNG stream and external inputs/ordering in tests; document when regeneration is intended, and include dense/extreme inputs. For physics, compare supported frame rates and use appropriate tolerances.

## Evidence levels and audit labels

| Evidence | What it supports | What it does not support |
|---|---|---|
| E0 Design/specification | Intent, hypothesis, proposed rules | Implementation or experience |
| E1 Static/code inspection | Presence, architecture, likely risks | Runtime behavior |
| E2 Automated tests/simulation | Tested rules, invariants, distributions | Actual human experience or all devices |
| E3 Input-driven playable observation (AI or human, identify which) | Observed flow, feedback, real runtime bugs on that build/device | Representative player enjoyment, general market success |
| E4 Structured target-player playtest | Observed experience, behaviors and feedback from sampled players | Universal claims; report sampling/setting limits |

Assign evidence per claim, not per entire project. Statuses: **PASS** (specified gate has adequate supporting evidence); **FAIL** (observed contradiction); **PARTIAL** (only some scenarios/evidence); **NOT TESTED** (not executed); **NOT APPLICABLE** (with rationale). A build can be functionally PASS and gameplay PARTIAL. If the environment lacks playable access, do not fabricate E3; state that code-level audit is not an experience verdict. Images/videos are useful evidence but distinguish passive observation from controlling the game.

## Instrumentation

Choose the smallest truthful data trace that answers the hypothesis. No personal data by default. Example protocol (adapt field names to project):

```json
{"event":"mechanic_resolved","run_id":"local-test-01","seq":42,"game_ms":12500,"config":"v1","scenario":"practice-a","mechanic":"M04","action":"confirm","result":"normal","timing_error_ms":72,"state_before":"ready","state_after":"recovery"}
```

Track as appropriate: action attempts and successful meaningful actions; paths and resource balance; choice offer/pick context; exposure and response latency; actual progress and goal; retry latency; death/failure cause; downtime; pace; tool discovery and reuse; alternative solutions; frame stability/input response. For systemic effects track source/target IDs, rule IDs, event order and before/after state. Use real timestamps and units. Record build/seed/mode/device/controls and sample counts; aggregate privacy-preservingly, store small traces or test artifacts when user/project asks. Never infer emotional experience solely from event frequency.

## Test design

- Baseline: preserve current behavior and reconstruct a representative full loop. If no baseline, label the first playable version reference.
- Candidate: isolate a high-impact change where possible. When multiple changes are coupled, compare a minimal functional pair vs complete combination and justify why isolation is impossible.
- Sampling: choose representative scenarios, seeds and input/device profiles. Include novice/first exposure, practiced/optimal, alternative, boundary/failure, pause/reload/retry, accessibility/low performance. A high-skill test agent is not a novice human; scripted “novice” behavior is a synthetic proxy and must be labeled.
- Controls: equal starting state, rules, input type where comparable; freeze random seeds for comparisons and use a range of seeds for robustness; report number of observations and variability where possible. Aggregate rates need denominators; not enough samples = provisional.
- Define threshold and guardrail before measuring (e.g., recovery never corrupts progress; target p95 latency based on supported devices; each independent strategy viable in intended context; player can explain failure cause). Thresholds derived from project goals, not arbitrary catalogue values.
- Human playtests when feasible: observe without coaching first; record actions, misunderstandings, affect self-report, unexpected strategies, voluntary stopping. Ask neutral questions ("What did you think would happen?" "What other option did you notice?"). Never treat a user's need for assist or desire to stop as test failure. For serious games assess intended skill/transfer separately.
- Iterate parameter ranges, not just values. Keep comparison outputs and rationale in versioned design record when appropriate. Re-run joint interactions and performance regressions after fixes.

## Acceptance specification and causal checks (V1.4)

Every chosen recipe is a proposed fixture, not proof it works. Before code/tuning, instantiate one record for each distinct rule and each relevant overlapping delta:
- **Given:** build/config version, initial state with units, input order/timestamps, RNG stream/version or exogenous events, dependencies, device/input and preconditions. A comparable baseline and candidate share the controllable conditions.
- **When:** execute concrete normal, boundary (before/at/after), invalid or conflicting events, and full-loop alternatives. Check state changes from authoritative data, not animation or self-reported success.
- **Then:** record expected state/output, invariants (e.g. conservation, idempotence, reachability), tolerances and timing boundaries, failure result and recovery, metric denominator/window and evidence gate. State whether unknown, partial success, multiple legal answers or intentional exit are legitimate.
- **Falsifier:** identify result that invalidates the rule or the causal/experience hypothesis; document difficulty and cognitive-load changes, player segment, alternative cause and safety/quality guardrail. Separate correctness gates (deterministic or explicitly stochastic E2) from experience claims (E3/E4); E2 success cannot upgrade E0 user enjoyment.
- **Observed:** keep actual outcomes separate from expectations, identify build/scenario, raw trace/test command, sample size and variability; if unrun, NOT TESTED and no invented metric.

Use paired comparisons where meaningful; vary seeds and initial states across a stated population rather than assuming a single seed generalizes. For human tests avoid treating repeated attempts or correlated observations as independent people; use counterbalanced order or separate naïve groups where learning effects matter. Report sampling limits, missingness and uncertainty (intervals where justified); no manufactured precision or universal sample count. Distinguish existence witness vs exhaustive proof/uniqueness with explicit equivalence classes vs search exhausted budget (UNKNOWN). Do not change acceptance thresholds after seeing results without versioning and explaining the retest. A design spec is allowed to be done without runtime evidence, but implementation/experience claims remain unverified.

Use [pattern-taxonomy.md](pattern-taxonomy.md) to resolve parent and child tests; perform a shared parent test once and a separate delta check, then test joint interactions and preserved project quality. A pass of one fixture does not ensure fairness, playability, release readiness or every valid state. Confirm stability over time only when the intended function actually depends on time; a static invariant need not require the player to wait.

## Player-facing copy and interaction gate (V1.4.1)

Apply when a change reaches the actual player interface. For a design-only task, specify the intended review; do not mark it passed. Developer records, scientific explanations chosen by the player and narrative are not ordinary UI filler.

- Walk the same real screens before/after: first playable loop, HUD, tutorial, choices, loading, result/failure/exit, settings, mobile or supported input variants. Inspect actual rendered text and dynamic states, not just source strings.
- Keep a visible element only if it helps the player act, choose, understand a result, avoid a loss or fulfills the game's intended content. Prefer clear layout, in-world clues, meaningful feedback and action labels. Remove decorative headings/numbers, filler badges, implementation terms, explanations of the visible interface and duplicate confirmations. Do not move filler into tooltips. Don't expose mechanic IDs, event IDs, QA evidence grades, stack traces or implementation steps in ordinary play. Show success text only when the result is not already evident or the player needs explicit confirmation, and show loading/status only for meaningful waits or actions. Never report unconfirmed success.
- Preserve necessary rule teaching, actual costs/risks, consent/security notices, accessibility labels, meaningful dialogue/worldbuilding and actionable recovery. Offer details on demand when useful; never mask real errors, wait or irreversible consequences.
- Compare actual non-narrative visible text under identical screen/state/language coverage, including repeated occurrences (consistent character or word metric). Compare clicks, waits and required confirmations on representative paths. If a further ~30% of non-story copy can be removed safely, continue; not a compulsory target. Report real reductions only, or NOT TESTED. Recheck legibility, layout, control, state truth, accessibility, actions and all outcome paths after subtraction.
- Use an external copy-QA skill (such as `product-copy-qa`) when available, or run these checks independently; failure of a critical rule is FAIL, missing runtime evidence is NOT TESTED/PARTIAL, not PASS. Keep test logs and implementation detail in the developer record.

## Lifecycle transition validation (V1.2)

For broad player-journey assessment or onboarding/return/sharing questions, use [player-experience-lifecycle.md](player-experience-lifecycle.md). Define the intended transition before choosing a metric; report eligibility, exposure, denominator, time window, sample and evidence level. Record first-value completion, meaningful decisions, voluntary stops, and opt-in return or sharing only where appropriate. Distinguish observed actions from self-reported motives; separate intended completion, no opportunity, missing data and actual blockage. A shorter satisfying session or no public sharing can be success. Compare baseline/candidate while preserving the intended experience, accessibility, factual promise, safe exit/resume and privacy; no universal engagement or retention thresholds.

## Evidence-driven gates (apply only relevant ones)

| Gate | Minimum question to resolve | Example verification |
|---|---|---|
| G1 Complete loop | Can a participant perceive a goal, make a meaningful action, receive feedback, then continue/finish/exit? | Observe a complete representative session, failure and/or alternative path |
| G2 Agency / meaningful decisions | Does an option change outcome, strategy, costs or opportunity? Is there a universal best? | Compare context-dependent alternatives including optimizer behavior |
| G3 Fairness / legibility | Can players reasonably predict danger, learn response, understand failure? | First exposure + repeat; cue/latency checks, no hidden penalties |
| G4 Responsiveness / accessibility | Is control reliable on supported inputs/devices, with necessary alternatives? | Timed interaction, remapping/cue alternatives, lower-performance device path where possible |
| G5 Progression / recovery | Does learning, capability or expression grow? Can users recover as intended? | Goal completion, reset/load, zero resource, boundary progression states |
| G6 System integrity | Are shared rules consistent, resources conserved, cascades bounded, exploit/fair creativity distinguished? | Interaction matrix, adversarial/long-run tests and scenario traces |
| G7 Pacing / autonomy | Do peaks/rest and reward patterns fit intent, including voluntary stopping? | Session timeline, observed play, skip/exit/pause, no coercive mechanics |
| G8 Experience evidence | Does the targeted audience actually experience desired mastery, curiosity, strategy, expression, etc.? | Structured target-player testing plus observations, clearly label unavailable evidence |

A checklist completion is not a product-quality certification. Aim for no known blocker/critical defect within exercised scope, no falsified core hypotheses without an action plan, and adequate evidence for any quality claim. Do not set all games the same fun score. A concrete baseline (e.g., "two distinct viable solutions under conditions A and B") is stronger than "add variety."

## Defect triage

- **Blocker**: prevents intended loop or progression, corrupts saves, input impossible, softlock, major accessibility barrier for stated audience.
- **Critical**: widespread unfairness, dominant exploit undermines core, broken recovery, critical rule inconsistency.
- **Major**: substantial repetitive friction, readability, significant pacing/balance issue, missing meaningful variation.
- **Minor**: localized polish, feedback/readability issue not blocking main flow.
- **Opportunity**: creative improvement with no demonstrated existing defect.

Impact, observed recurrence, confidence, reproduction and scope are separate. For each finding report actual vs expected, evidence level, specific file/route/trace if available, severity, hypothesis/fix, regression test and status. Do not assert subjective preference is a blocker. Use design decisions and player evidence to arbitrate. Preserve the previous approved quality floor; no fix counts if it breaks art/fidelity/physics/interaction/export/persistence obligations elsewhere.
