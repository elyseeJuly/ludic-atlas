# Mechanism selection and systems composition

Use alongside SKILL.md. The following is a project-independent extension of the twenty source patterns, not additional rules from @gognaa.

## Diagnose, then select

| Player/design problem | Pattern candidates | Test of fit | Common false cure |
|---|---|---|---|
| Decision is meaningless; always choose the same route | M01, M02, M08 | Different states/skills favor different choices | More arbitrary numeric choices |
| Repetition feels flat; not enough mastery | M03, M04, M09, M16 | Readable cue, learnable response, improved performance | More particles, bigger score, ever tighter timers |
| Upgrades feel interchangeable | M05, M06, M07 | Acquired ability changes tactics, not just stats | Hundreds of minor +1 upgrades |
| Difficulty becomes hopeless or opponent dominates | M07, M09, M11, M14 | Counterplay and recoverability without erasing achievement | Hidden rubber-banding and arbitrary punishment |
| Sessions stall or lose dramatic shape | M10, M12, M18 | Contrasting states and credible resolution | Permanent intensity, mandatory countdown |
| Failure seems random or wasted | M09, M13, M14, M16 | Actual progress and learnable cause, low unnecessary friction | Exaggerated near misses |
| World lacks curiosity or revisitation | M17, M19, M20 | Discoverable alternate routes, reused abilities, consistent laws | More collectible markers and one-off keys |
| World feels scripted and systems isolated | M06, M08, M19, M20 | Novel solutions arise from interactions | Bespoke scripted reactions per encounter |
| Discovery/reward feels predictable | M15, M17, M19 | Optional genuine surprises with meaningful normal play | Paid random packs or mandatory grind |
| Creative expression/relaxation feels shallow | M19, M20, optionally M06/M17/M18 | Tools expand design space and understanding | Forced combat/scoring/pressure |

Treat the matrix as diagnostic, not an adoption checklist. Before selection, use [pattern taxonomy](pattern-taxonomy.md) and inventory existing rules; record reuse and aliases rather than counting a parent plus its derivative as two implementations. Document the causal discriminator, intended difficulty/load change and counterfactual before adding a new rule. Identify player-facing benefit in the game's specific context and record why alternatives were rejected.

## Genre-sensitive starting points

- Precision action/rhythm: responsive input, M04/M09, legible feedback, M03 if continuity matters, M14/M16 when repeated practice is intended. Do not sacrifice musical/physical intent to score spectacle.
- Strategy, management, economy: M01/M05/M06/M07/M08/M20; analyze horizon, opportunity costs, resource sinks, composition and balancing. M11 only if it supports fair match design.
- Roguelike/short-run: M05/M06/M01/M02/M08 and real retries M14; preserve deliberate run stakes and don't require random rare rolls for viability.
- Exploration/discovery: M17/M19/M20, optional M01/M08 for meaningful route choices, M18 as pacing; M15 only as earned curiosity rather than incentive trap.
- Competitive racing/multiplayer: M16/M09/M07 or mode-appropriate M11/M12; test fairness, reachability, synchronization and accessibility. Ranked mode may intentionally exclude catch-up.
- Construction, sandbox, creative tool, story, cozy: M19/M20 and gentle M17/M18; use expression, authorship, sensory pleasure and autonomous choice as core outcomes. A build tool might need undo, precise snapping and true export far more than a score system. Preserve artistic and simulation standards.
- Educational/serious games: map mechanic to learning/transfer, autonomy and accessible feedback; avoid ranking learners on disability or speed, pressure, monetized randomness and deceptive engagement tactics. Assess learning vs game score separately.

## Core loop and time scales

Describe three horizons only where the game genuinely has them:
- Moment-to-moment (input, perception, responsiveness, resolution)
- Session/run (goal, meaningful tradeoff, progression, rest, termination/re-entry)
- Long-term (new capabilities, knowledge, expression, narrative change or self-chosen mastery)

Each horizon should feed another without becoming mandatory empty tasks. Progression should alter possible actions or player understanding, not only add values. A five-minute complete loop with real decisions is better evidence than hours of filler. For an open creative project, success criteria may be quality of an artifact, workflow control, fidelity, discovery or expressive range, not win/loss.

## Compose mechanisms through contracts

For every selected pair with distinct contracts, record an interaction edge: A causes B / consumes B / modifies B / gates B / competes with B / neither. Clarify order and state ownership. Distinguish reinforcing feedback (snowballing), balancing feedback (limits/catch-up), and orthogonal mechanisms that may add clutter.

| Combination | Desired relationship | Conflict to test |
|---|---|---|
| M01 + M08 | Scarcity makes safe vs risky route contextual | Safe route cannot sustain minimum resources; impossible recovery |
| M02 + M03 + M04 | Mastered execution builds a stake; voluntary settlement makes risk a decision | Streak + unbanked loss + narrow window punish same error three times; trivial actions farm pot |
| M05 + M06 + M07 | Build identity and situational adaptation | Offered upgrades never viable vs existing enemy pool; universally best synergy |
| M09 + M04 | Legible warning enables precision response | Reaction budget insufficient after latency; normal success useless |
| M13 + M14 + M16 | Honest progress, frictionless practice, own record | False “almost” metrics, retries leak state; ghost comparison inequivalent |
| M10 + M18 | Power inversion provides contrast in pacing | Buff frequency erases vulnerability, fake rest adds new tasks |
| M11 + M12 | Opportunities to recover before match resolution | Shrinking zone punishes trailers before catch-up; assistance incentivizes camping/lagging |
| M17 + M19 + M20 | Tools and consistent interactions make routes emerge | Shortcut skips critical state or essential tutorial, arbitrary exceptions undermine trust |
| M15 + M05/M06 | Occasional earned variety creates new build possibilities | Essential build gates rely on luck, reward variance dominates skill |
| M19 + M08 + M20 | Tool choice, scarce resources and environment create alternative solutions | Novel tool combination bypasses all scarcity or creates permanent deadlock |

For a system-heavy game, construct state/property and rule tables:
- Entities and capabilities, resource ownership, space/topology, time, modifiers.
- Each rule: event, guards, targets, reads, writes, priority, reentrancy, bounds and feedback.
- Generate an interaction graph, probe pairwise interactions plus chains of length 3+ that can amplify. Design a small original situation with at least two legitimate approaches arising from rules. Test generalization in a different situation with the same rules.
- Prefer a finite work queue or explicitly bounded cascade, idempotent events, consistent authoritative resolution. Treat creative tactics as legitimate unless they break an explicit invariant. Avoid unnecessary blanket restrictions.

## Model useful quantitative tradeoffs

Do not claim these equations are empirical laws. Use as bookkeeping or hypotheses:
- Risk: expected net outcome = sum over outcomes of probability × net value; include time, failure recovery, variance, and subjective skill. A low-variance choice can be rational even with lower expected reward. Do not combine time, health and value without an explicit utility assumption; report separate metrics if not comparable.
- Shared resources: next stock = current + earned − spent, bounded by intended capacity. Simulate stock under novice, expert, conservative and exploit policies. Include emergency fallback and every sink/source.
- Synergy: compare baseline B, isolated A, isolated C, and combined AC on comparable contexts; interaction term AC − A − C + B reveals non-additive effect for compatible scalar metrics. Non-numeric behavior changes need scenario evidence, not arithmetic.
- Catch-up: define bounded monotone function of meaningful gap, hysteresis/cooldown and clear taper to zero. Test intentional losing and whether leading continues to be rewarded.
- Timing: total perfect window is not half-width; define boundaries against authoritative timeline, calibration offsets, stable input timestamp and feedback synchronization.
- Closing space: compare time available to travel against player mobility, path obstruction and reaction margin, including slowest supported mode. Unreachable areas are not interesting difficulty.
- Reward distribution: define expected baseline, variance, worst-case drought and guarantee semantics, with outcomes independent of reveal. Validate seeded event reproducibility and total economy impact rather than only rare item odds; drought protection changes marginal frequency.
- Pace: plan rough intensity as a curve with peaks and real rest based on observed cognitive/physical/emotional demand; not a mandate for monotonic escalation or fixed duration.

## Preserve player autonomy and accessibility

Offer difficulty/accessibility options compatible with the target experience: alternative cues, remapping, adjustable hold/press timing, readable UI, reduced motion/flashing, calibration, skip/replay and pause/exit. Test that assist modes don't create an unintended mandatory advantage in competitive modes; separate comparisons when necessary. Maintain the project's stated art, science, narrative or simulation fidelity. Do not add manipulative incentives to compensate for missing core play.

## Worked illustrative design probes (not claims about existing builds)

- Deep-sea collection exploration: hypothesis that reusable sampling tools and physical/environmental rules create curiosity. M19: one spectrometer reveals previously ambiguous samples and identifies new signals elsewhere. M20: visibility, current and sampler stability interact consistently across sites. M08 optional: reserve battery only when this fits the relaxed experience. Verify a newcomer identifies a clue, returns with the tool, uses it in an unplanned habitat; compare before/after.
- Gesture-based music game: hypothesis that touch feedback currently lacks performance identity. M04: calibrate event-timing judgment against audio/input clocks, distinct normal/perfect outcomes; M03: streak only for meaningful beats; M14/M16 optional practice mode. Confirm music remains legible, latency and pause behavior, beginner normal response, expert timing improvements, reduced-motion alternative. Do not generate random effects solely to inflate combo.
- Space salvage: hypothesis that risk and material allocation shape strategy. M01: safe salvage and hazardous high-yield opportunity with visible conditions; M08: shared repair/operation budget; M19/M20: reusable tools and environment properties. Compare realistic profit/time, depletion, damage/recovery, alternative routes, bankruptcy fallback. Do not insert blanket catch-up or instant death retry into a persistent debt narrative without approval.

## Lifecycle-led mechanism selection (V1.2)

For broad audits or stage-specific problems, consult [player-experience-lifecycle.md](player-experience-lifecycle.md). Map attraction, activation, immersion, voluntary return and voluntary advocacy to project intent, not a compulsory funnel. Diagnose the first-value transition independently of replay depth; distinguish an intentionally finished experience from a retention problem and publication/marketing from in-game quality. Choose the minimum useful mechanism or non-mechanic repair; validate the immediate improvement and downstream autonomy/quality guardrails.

## Portfolio-derived composition (V1.1)

For P01–P25 definitions, read portfolio-patterns.md; use pattern-taxonomy.md to separate core candidates, derivative patterns, systems and principles; for hypothetical applications, read case-studies.md. Use both M and P families, not a mandatory checklist. Select based on the broken experience.

| Intended experience or bottleneck | Candidate combination | System contract and falsifier |
|---|---|---|
| Scientific exploration: catalogue clicking without inference | P01 + P02 + P03 + M19 | Distinct world and observation state; reusable tools enable a discriminating test. If all outcomes are identical after a click, reject. |
| Causal narrative, persistent salvage | P04 + P05 + P14 + M08 | Stable object identities, event journal, bounded transitions, explicit real vs hypothetical branches; replay must not duplicate value. |
| Construction or collection with shallow rewards | P06 + P19 + P24 + M20 | A functional artifact is produced by real actions and remains inspectable; disconnected parts or mere counts cannot satisfy goals. |
| Tactical strategy with one dominant stat | P09 + P11 + P18 + M08 | Legible tradeoffs and coordination costs; compare feasible policies at extreme and typical states. |
| Relaxing, expressive or rhythm-based play | P07 + P08 + P20 + optional P23 | Preserve intentional rest, safe recovery, authentic player input and voluntary mastery; absence of punitive failure is not absence of meaningful choice. |
| Puzzles disclosed by their own hints | P16 + P17 + P03 | Verify public rules, solvability and alternative solutions; give safe learning examples then require transfer rather than showing the answer. |

When combining these, define the shared state and event order first; distinguish player knowledge from facts, player-authored output from proxy score, and illustrative cases from current observed evidence. Do not transplant numerical conditions, named narrative, assets or exact puzzle layouts into another game.
