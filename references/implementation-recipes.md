# Implementation Recipes

[简体中文](../zh-CN/references/implementation-recipes.md)

## How to use

This guide contains original implementation instructions for all 45 entries (M01–M20 and P01–P25), not 45 independent mechanics or tested code modules. See the [source patterns](mechanics-catalogue.md) and [extension patterns](portfolio-patterns.md). The original cards' illustrative values are attributed parameter seeds; choose P-series parameters for the actual project.

- Read the [taxonomy](pattern-taxonomy.md), inventory existing and planned rules, and maintain one primary contract per rule. Derivatives refer to their parent and test only the delta; systems and principles support the implementation, not additional gameplay counts. Record difficulty, cognitive load and opportunities for reuse.
- Prefer real world changes, meaningful action labels and clear results as feedback. Show costs, risks, rules and recovery when needed. Keep recipe IDs, internal events, test statuses and redundant explanations out of ordinary player UI. Retest changes against the copy and interaction gate in [validation](validation.md).
- Diagnose the intended experience and bottleneck using the [lifecycle](player-experience-lifecycle.md). Load only relevant recipes; adding no mechanic is a valid decision. Preserve design, art and approved quality baselines.
- Default to the existing project's technology, events, functions, inputs, assist options and feedback. Parameter names below are suggestions, not mandatory APIs. Define actual values, units, bounds, rationale, ownership and tuning method.
- Inspect authoritative design, code, runtime and persistence before changing anything. Implement only when requested; for design-only work deliver rules and tests. If there is no runtime access, state E0/E1 limits instead of claiming playable verification.
- Deliver a complete input-to-outcome-and-recovery loop. Isolated demos, hardcoded cases or fake data cannot replace real functionality. A vertical slice is a validation starting point, not a quality ceiling. Do not trade away fidelity, physics, export, performance or accessibility.
- Acceptance checks are necessary, not sufficient for a product release. Test interactions, recovery, regression, devices and target players separately. Every counterexample is an E0 proposed test, not a pass record. Freeze expected results, tolerances, ordering, failure criteria and data before running reproducible fixtures. Establish state correctness first, then player experience.

### Adaptable preamble

> Given the current project, gameplay goals and approved quality baseline, identify the real consumers of each rule and save boundaries. Explain why this intervention fits and what must not change. Specify an executable input → state transition → feedback → next decision/recovery loop; reuse systems and centralize tuning. Do not introduce compulsory steps that harm autonomy or playability. Define acceptance and evidence before implementation; report actual changes, configuration, regression scope, observations and unverified items. Do not change code for a design-only request.

## Index

- M01–M20: source-indexed risk, choices, skill, pacing, progression, exploration and systems.
- P01–P25: extensions covering knowledge, causality, construction, expression, roles, autonomy, transactions and functional validation.
- Entry format: developer instruction → parameters and bounds → minimum acceptance → counterexample and decision criteria.

## Source patterns M01–M20

### M01 Risk and Reward

- **Developer instruction:** Offer a reliable path and a visibly riskier, better-paying path to the same reachable goal. Integrate time, resources, injury and recovery rules; signal tradeoffs before commitment and resolve success and failure separately.
- **Parameters and bounds:** reward_ratio, risk_cost, recovery_cost; the source's roughly 3× example is gross reward, not net benefit. Tune net return and variance.
- **Minimum acceptance:** Test safe, risky and failed routes from the same start. The safe route can succeed; skill can justify taking risk; no hidden cost or universally dominant route.
- **Counterexample and decision criteria (not run):** From identical starts and paired random scenarios, log total gain, failure loss, resources and time (separate units; declare a utility model if combining them). Compare distributions across risk preferences and skills. If one route dominates net outcome and risk in every relevant feasible state, reject the design; 3× gross reward alone does not pass.

### M02 Press Your Luck

- **Developer instruction:** Separate temporary unbanked rewards from permanent banked value. Grow the unbanked stake on valid success; let the player bank during explicit legal windows. Failure clears only the declared loss scope. Commit, feed back and save atomically; banking and failure compete on the same attempt version with declared simultaneous-event priority.
- **Parameters and bounds:** growth_curve, bank_window, pending_cap, loss_scope; doubling is only one possible curve.
- **Minimum acceptance:** Fail before and after banking; test repeated inputs, reload and timing boundaries. No double grant or loss of protected banked value; both banking and continuing have valid purposes.
- **Counterexample and decision criteria (not run):** With pending=10 and banked=20, legal banking then failure yields 30 (excluding other declared losses); failure before banking yields 20. Apply declared priority at equal times. Replay the same ID across persistence interruption; the balance must match single execution.

### M03 The Combo Meter

- **Developer instruction:** Track streaks of valid actions with expiry based on the authoritative game clock. Update by validity/diversity rules, communicate combo strength and handle termination. Synchronize gameplay events, pauses and input.
- **Parameters and bounds:** streak_window, source seed 2s; valid_action, combo_cap, decay, expiry_policy. Retune to action cadence.
- **Minimum acceptance:** Before, exactly at and after window boundary; pause/resume, multiple events in one frame, invalid farming and different frame rates. Counts and action feedback agree.
- **Counterexample and decision criteria (not run):** Define W, endpoint inclusivity and clock. Test t_last+W−ε, t_last+W and t_last+W+ε, suspended clock, replayed action and invalid action. Derive expected count from rules, not HUD. If trivial farming dominates meaningful performance, the experience hypothesis fails.

### M04 Perfect Timing

- **Developer instruction:** Map the primary action to an authoritative reference time; within a normal valid interval distinguish a tighter timing window. Grade actual action outcomes with readable visual/audio cues, calibration, assist settings and pause/input integration. Preserve the existing action.
- **Parameters and bounds:** perfect_width_ms source seed 80–120ms total width; early/late, latency_offset, grade_effect. A 3× effect is suitable only in some contexts.
- **Minimum acceptance:** Test boundary timestamps, real input, varying latency and frame rates. Normal success remains meaningful, assists work, and judgement matches audiovisual cues.
- **Counterexample and decision criteria (not run):** Define total W, left/right half widths and boundary semantics, and convert input timestamp to reference clock (ms). Symmetric W=100ms means ±50ms, not ±100ms. Replay identical timestamped inputs across frame rates/devices within measurement tolerance; measure end-to-end latency with real inputs, not calibration as a cover for desynchronized feedback.

### M05 Pick One of Three

- **Developer instruction:** Create a pool of functionally distinct upgrades with eligibility predicates. Present a small choice group at a safe decision point; preview effects/tradeoffs, accept exactly one selection and apply it to actual behavior. Persist pending offers.
- **Parameters and bounds:** offer_count can start at 3; eligibility, weights, duplicate_policy, skip_policy.
- **Minimum acceptance:** Exhausted pool, same-type/conflicting choices, repeated confirmation and reload; compare builds across contexts. No fixed best option or false choice.
- **Counterexample and decision criteria (not run):** Freeze offer RNG and candidate eligibility; define fallback when the pool is scarce. Repeated submission of the same ID grants one upgrade only; skipping cannot silently deduct resources. Compare visible offers and actual later capabilities under identical starts and differing contexts. Renaming or changing a multiplier with one permanently optimal choice does not establish meaningful exclusivity.

### M06 Synergy

- **Developer instruction:** Give existing abilities semantic tags and specific triggers. Implement individual effects first, then let compatible tags modify one another during declared events. Specify order, stacking, chain budget, feedback and persistence.
- **Parameters and bounds:** tags_per_item, cross_tag_fraction; source seeds 1–2 tags and about 1/3 cross-tag responses; chain_cap, stack_policy.
- **Minimum acceptance:** Baseline, individual effects and combined effects; permute only rules claimed commutative, otherwise verify declared order, repetition and extreme stacks. Interesting functional effects without unbounded economy or loops.
- **Counterexample and decision criteria (not run):** Declare which modifiers commute, which require order, same-event reentrancy and termination. Compare B, A, C, AC from a fixed start; AC−A−C+B applies only to same-unit, same-condition scalar values. Exceeding chain budget or reentrancy cannot silently duplicate rewards. Check changed action verbs and trajectories independently.

### M07 Hard Counters

- **Developer instruction:** Build entities or strategies with differing strengths and a readable interaction matrix; arrange at least two differently constrained encounters. Give disadvantaged players real opportunities to switch, reposition or counter indirectly. Use feedback beyond color coding.
- **Parameters and bounds:** type_count seed 3; counter_strength, switch_cost, mix_ratio. Hard counters may instead be soft.
- **Minimum acceptance:** Pairwise and mixed encounters, including lack of counter equipment. No universal strategy or irrevocable loss at entry.
- **Counterexample and decision criteria (not run):** Define strength units, conditions and switching cost, validate matrix rows/columns, test mixed opponents and missing equipment with comparable resources and skill policies. Record if there is no legal response or a strategy always wins in target contexts; do not require every design to be perfectly symmetric.

### M08 One Resource, Two Uses

- **Developer instruction:** Bind two real needs to one observable limited resource. Integrate production, consumption, capacity, priority and recovery with existing events. Show opportunity cost and legal options when funds run short.
- **Parameters and bounds:** capacity, earn_rate, cost_A/B, fallback; tune against typical loop income/expenditure, not fixed damage.
- **Minimum acceptance:** Both expenditures have legitimate uses; zero and full stock, same-frame contention, failure, reload, long simulation conserve stock without softlock.
- **Counterexample and decision criteria (not run):** Reconcile each event: ending=beginning+income−spending±declared adjustments (record overflow separately). If two consumers contend for the last balance, only the valid one succeeds. Demonstrate opportunity cost across at least two contexts and legal recovery or completion at zero stock; reconsider if either use is always best.

### M09 Telegraphed Danger

- **Developer instruction:** Define windup, active impact and recovery states for danger. Derive cues from the same state machine, offer distinguishable signals and a usable response window, and align collision, animation and interaction.
- **Parameters and bounds:** windup_s source seed about 0.6s; strike/recovery, reaction_margin, cue_variants; adapt to input and accessibility.
- **Minimum acceptance:** Boundary hits, occlusion, overlapping hazards, first and repeated exposure; cues precede actual impact, with at least one achievable response.
- **Counterexample and decision criteria (not run):** Measure net time from earliest actually perceptible cue to latest actionable input, accounting for measured device/render/input latency and action startup. Test occlusion, alternate auditory cues and slowest supported setup. Strike state must agree with physics/animation; no post-hoc telegraph. Fail if no legal response window exists.

### M10 The Power Spike

- **Developer instruction:** Transition between a restricted state and temporary changed abilities under explicit acquisition conditions. Change actual action permissions or system response, signal expiration, handle cancellation, repeated acquisition, pause and cleanup.
- **Parameters and bounds:** duration_s seed 10s, warn_s 3s (source); rarity, refresh/stack, expiry_fallback.
- **Minimum acceptance:** Complete acquisition-to-expiry loop. Stacking, reload, pause and expiry must leave no stale permissions or unsolvable state; normal play remains worthwhile.
- **Counterexample and decision criteria (not run):** Test pickup and expiry at equal timestamps, refresh and equipment changes by declared priority; compare permissions and state before and after expiry. No stale powers or inaccessible trap. If only damage multiplier changes without experience impact, classify as numeric variant; log normal-action availability.

### M11 The Comeback

- **Developer instruction:** In appropriate competitive modes, offer temporary visible, capped opportunity proportional to meaningful deficit. Taper when catching up; do not win for the player. Provide disabled or separately specified competitive rules.
- **Parameters and bounds:** gap_metric, curve, max_assist, zero_gap, cooldown; start with strategy simulation.
- **Minimum acceptance:** Leading, trailing and close states, oscillating thresholds and intentional underperformance. Help improves chances without guaranteeing victory; leading still matters.
- **Counterexample and decision criteria (not run):** Define metric direction, units, maximum assistance, hysteresis and removal point. Compare same starting states with/without help, intentional trailing then recovery, repeated threshold crossings. Ensure opportunity curve does not guarantee outcomes. Fail if deliberately losing beats legitimate leading or switching chatters.

### M12 The Closing Space

- **Developer instruction:** Stage the shrinking usable area or opportunity budget. Announce each next state and route ahead of contraction; verify reachability using slowest legal capability and retain meaningful endgame choices.
- **Parameters and bounds:** stage_count seed 5, notice_s 30 (source); shrink_rate, travel_margin, penalty_curve.
- **Minimum acceptance:** Different initial states, mobility and obstructions; announcement boundaries, synchronization and ending. No unavoidable loss due to unreachable safe area. Omit if contrary to relaxed exploration.
- **Counterexample and decision criteria (not run):** For each stage verify actual path time plus reaction/preparation budget fits available time, separating obstacles, mobility differences and intended risk. Unreachable routes outside explicitly declared failure conditions are defects. Compare announcements and boundary updates; check endless endgame or stalling.

### M13 So Close

- **Developer instruction:** Use actual attempt records to show current progress, comparable personal best and goal. Use real milestones for nonlinear goals, never fabricated progress; offer retry, cause review or exit.
- **Parameters and bounds:** progress_metric, goal_denominator, record_version, comparison_mode.
- **Minimum acceptance:** Early/late failure, nonlinear paths, old-version records and actual success; honest feedback, no coercive retry.
- **Counterexample and decision criteria (not run):** Define progress units, reference version and unequally weighted milestones. Recompute display from actual trace; show distinct milestones rather than false percentages across incomparable branches. A 10% fixture cannot display 90%. Define personal-best update order; exit is available.

### M14 Instant Retry

- **Developer instruction:** Define attempt boundary and allow one-action reset at a safe failure point. Preserve explicitly allowed meta-progress and clear transient input, objects, timers, audio/visual state and subscriptions. Return to accepting input, not merely showing the scene.
- **Parameters and bounds:** retry_latency, source seed <1s as a candidate; snapshot_fields, seed_policy, meta_whitelist.
- **Minimum acceptance:** Repeated retries and inputs mid-transition; compare starting state, resources, listeners and memory. Measure time to playable input and preserve exit.
- **Counterexample and decision criteria (not run):** Measure retry input to next accepted valid input (ms); separately record death animation/menu wait, not just first frame. Repeat N cycles with stale async events; compare authoritative state hashes excluding declared persistent fields and active subscriptions. Persistent consequences must survive resets; stop retries on detected failure.

### M15 The Surprise Reward

- **Developer instruction:** Only when exploration or normal play is valuable, provide a declared base reward and optional surprise for earned outcomes. Results are independent of reveal animation; persist grants, duplicates and protection logic. Reveal is skippable.
- **Parameters and bounds:** base_probability source seed 5%, guarantee_by 30 (including the 30th), reveal_s 2; budget, pity_reset, duplicate_policy.
- **Minimum acceptance:** Seeded runs, sampled distributions, streak extremes, reload and skip. No real-money chances, false near-misses or essential progress dependent on luck.
- **Counterexample and decision criteria (not run):** Define independent base p, protection counter, reset and forced Nth grant. If the first N−1 miss, Nth succeeds; effective long-run rare frequency is not p. Use controlled RNG for boundaries, reload and atomic grants; estimate distribution and uncertainty from independent cycles. Verify base gameplay value and optional reveal.

### M16 Race Your Ghost

- **Developer instruction:** Record comparable personal bests under the same version, mode and conditions. Replay without collision or influence on real state; compute gaps from actual progress/milestones. Allow disable, deletion or nonparticipation.
- **Parameters and bounds:** sample_hz source seed 20 (visual replay only); interpolation, progress_key, version_key, format_limit; timing uses authoritative events, not pose interpolation.
- **Minimum acceptance:** Different frame rates, branching routes, corrupt/incompatible records, best replacement and lead sign; no interference with input.
- **Counterexample and decision criteria (not run):** Samples are presentation. Use comparable actual start/end or checkpoint times under identical route/version/rules. No false gaps when branch progress has no corresponding point. Replay the same log at varied frame rates with documented interpolation tolerance; ghost cannot affect real collisions or ranking.

### M17 The Hidden Shortcut

- **Developer instruction:** Connect the main route and a discoverable alternative to the same valid goal. Supply inferable environmental clues, execution requirements, real savings and protected mandatory state; do not hardcode a sole solution.
- **Parameters and bounds:** time_saving source seed 10–15%; clue_strength, execution_cost, reachability.
- **Minimum acceptance:** First exploration without hints, practiced route, failure recovery and progression flags. Main path remains complete; essential teaching/state cannot be skipped.
- **Counterexample and decision criteria (not run):** Measure full route time/cost for identical start/end and abilities, including failed return travel; distinguish map reachability, required state and discovery clues. If shortcuts bypass essential state, main path is silently penalized or clues require external guides, reconsider rather than merely matching 10–15%.

### M18 Tension and Release

- **Developer instruction:** Sketch intensity over time with real action peaks and voluntary rest. Define intensity through cognitive, motor, emotional and risk load. Do not sneak mandatory tasks into quiet periods; support pause, exit and optional skip.
- **Parameters and bounds:** rest_s source seed 20–30s (conflict-game example); peak_length, intensity, rest_choice. Peaks need not always increase.
- **Minimum acceptance:** Record full-session intensity and rest, check actual interruptions, fatigue, empty waiting and padding against the target style.
- **Counterexample and decision criteria (not run):** Define genre-relevant observed intensity measures separately (motor, danger, cognition, emotional self-report) and comparable sessions. Real rest has no compulsory task. Compare identical content with voluntary stopping/staying versus no rest. Do not treat ever-rising peaks or longer dwell as success.

### M19 Tools That Open the World

- **Developer instruction:** Reveal visible opportunities beyond current abilities; after acquiring a reusable tool, practice it in ordinary gameplay and open known/new locations under the same capability rule. Preserve reasonable alternative solutions and memory cues.
- **Parameters and bounds:** capability_predicates, contexts; three locations in the source are only an initial example; acquisition, rediscovery.
- **Minimum acceptance:** Old and new locations, ordinary tool use, unexpected legal solutions, reload and boundary reachability. Avoid a one-use key disguised as a tool.
- **Counterexample and decision criteria (not run):** Test permission matrix (before/after acquisition × old/new/ordinary contexts) using one capability predicate. Valid alternatives cannot be blocked by scripted flags. If the tool opens one door or has no normal utility it fails this progression hypothesis. Do not turn learned rules into required unlock items.

### M20 Systems That Collide

- **Developer instruction:** Select existing object properties; define reusable interactions across scenes and a causal event graph. Specify boundaries, priorities, propagation, termination and readable feedback. Build different legitimate solutions produced by the same rules.
- **Parameters and bounds:** rule_priority, scope, event_budget, repeat_policy. The source suggestion of at least two meaningful connections for a new element is a heuristic.
- **Minimum acceptance:** Pairwise and chains of three or more effects, order conflicts, reentrancy and novel unscripted situations. Preserve fair creative solutions, fix runaway effects and resource duplication.
- **Counterexample and decision criteria (not run):** Record rule read/write sets, priority and termination budget; test pairwise interactions, cycles, simultaneous triggers, cross-scene consistency and new combinations with computable expected outputs. Budget truncation must be logged and converge under declared policy; if every solution requires special scripting, do not claim emergence.

## Extension patterns and quality constraints P01–P25

### P01 Knowledge as Progression

- **Developer instruction:** Let understanding a rule improve at least one reusable action or strategy without changing character capabilities. Use P02 to distinguish observations, inferences and supporting evidence if a journal is needed. Provide comparable situations, experimentation and feedback before requiring transfer; avoid level gates that force reading.
- **Parameters and bounds:** reusable_decision, observable_cue, transfer_context; optional knowledge_state records system information, not actual understanding.
- **Minimum acceptance:** Novice and knowledgeable players face the same situation; rules work without opening an encyclopedia; mistaken inferences can be corrected; decisions differ.
- **Counterexample and decision criteria (not run):** Hold permissions, equipment and initial state fixed; compare actions of players familiar and unfamiliar with the rule in an unseen context. Knowledge progression requires direct application without a journal click or quest flag. Automatic records do not prove understanding; transfer requires E4.

### P02 Separate World State from Player Knowledge

- **Developer instruction:** Model objective world state separately from what each player can know. Observations add evidence rather than change facts. Multiple channels may reveal the same fact; record provenance, known and uncertain information, and authorized actions.
- **Parameters and bounds:** world_id, evidence_id/source, knowledge_scope, conflict_policy.
- **Minimum acceptance:** Two saves of the same world with different knowledge, false testimony, new evidence and reload; unknown is not absent, and facts remain consistent.
- **Counterexample and decision criteria (not run):** Construct fact F, contradictory reports and permissions A/B. Observation updates only the respective evidence; isolate agents. Correction must not rewrite F; reload preserves confidence, provenance and visibility. If information never changes player choices, classify as system support.

### P03 Falsifiable Observation Tasks

- **Developer instruction:** Provide at least two plausible competing explanations and observation conditions that distinguish them. Implement actions that genuinely change sampling or measurement, comparative results, distinct invalid and undetected outcomes, and revisable conclusions.
- **Parameters and bounds:** hypothesis_set, measurement_validity, sample_condition, independence_rule.
- **Minimum acceptance:** At least one test distinguishes the hypotheses; invalid, negative and uncertain outcomes differ; duplicate records are not independent evidence.
- **Counterexample and decision criteria (not run):** Specify H1/H2, expected distributions or discrimination thresholds, noise and confounders. Control irrelevant variables, source dependence, units and error. Paired measurements of one specimen under different conditions may distinguish hypotheses but are not two independent specimens. If all available observations are indistinguishable or invalid measurements count as negative, the design fails. Permit uncertainty when evidence is insufficient.

### P04 Object Biography and Persistent Memory

- **Developer instruction:** Give objects stable IDs and meaningful event histories. Route creation, inspection, exchange, repair and loss through a shared event record. Distinguish tradable entities/inventory from irreplaceable personal records; support inspection and version migration.
- **Parameters and bounds:** object_id, event_schema, journal_retention, ownership_boundary.
- **Minimum acceptance:** Transfer, sale, repair, identical names and save/restore; histories do not cross identities or duplicate accounting; deletion follows a defined contract.
- **Counterexample and decision criteria (not run):** Use two identically named objects A/B and unique event IDs; specify identity inheritance for transfer, repair, merging and splitting. Replaying events must not duplicate stock or history. Check whether history changes visible disposition or value; decorative logs alone are not a new mechanic.

### P05 Causal Replay and Counterfactuals

- **Developer instruction:** Record decisions, dependent events, exogenous inputs and random streams from a reproducible initial state. Distinguish endogenous events recomputed on a branch from unchanged exogenous events, and real branches from counterfactual previews. Change one decision and recompute causal differences. Read-only previews with exit are sufficient; only if actual branch commitment is authorized, define confirmation, rollback limits and protections against duplicate rewards.
- **Parameters and bounds:** snapshot_id, event_seq, RNG_stream/version, exogenous_inputs, branch_scope, commit/replay_policy; a single seed does not guarantee reproducibility.
- **Minimum acceptance:** Changing one decision yields downstream differences; previews cannot contaminate the actual state, replay cannot duplicate resources, and reload reproduces the outcome.
- **Counterexample and decision criteria (not run):** Freeze snapshot, version, timebase, external inputs, RNG streams and event order; original replay must be equivalent within stated physical tolerance. Change only the specified decision and recompute endogenous events; different external inputs invalidate a strict counterfactual. Isolate preview I/O, rewards, saves and network side effects; assert read-only mode cannot commit. If commitment is supported, specify conflicts, rollback and irreversible boundaries.

### P06 Visible World Response

- **Developer instruction:** Map action events to actual world property changes, and derive perceptible feedback from those changes. Differentiate valid, invalid and distinct actions/intensities using existing physics, rules and presentation.
- **Parameters and bounds:** action_event, effect_predicate, state_delta, cue_latency.
- **Minimum acceptance:** Identical inputs in different contexts, invalid actions, combinations and reversal; feedback reflects verified state rather than fallback celebration.
- **Counterexample and decision criteria (not run):** Compute expected feedback independently from authoritative state; inject success, failure and cancellation, and identical actions with different effects. Compare actual visual/audio events with state timing. Celebration cannot fabricate outcomes. As a feedback-readability fix, this is a principle sharing truth with its relevant M/P owner.

### P07 Meaningful Inaction

- **Developer instruction:** Make rest, silence or WAIT a legal action or interval. Define effects on progress, resources, time and accidental inputs. Distinguish pause/idling from intentional rest; action and inaction should both have situational value.
- **Parameters and bounds:** wait_duration, tacet_window, cost, pause_semantics.
- **Minimum acceptance:** Intentional wait, normal input, accidental input, pause and sustained idling; assistance is not credited as player action, and waiting cannot generate unlimited rewards.
- **Counterexample and decision criteria (not run):** Specify wait duration, clock pause, and no-input versus explicit WAIT semantics. Compare actual feasibility and opportunity cost of WAIT/ACT in the same state; distinguish input failure. Always-optimal waiting or unchanged outcomes do not demonstrate a decision mechanic. Relaxed appreciation may explicitly have no strategic requirement.

### P08 Gentle Failure and Recoverable Consequences

- **Developer instruction:** Provide understandable, bounded, reversible costs or adjustments for poor actions. Permit lossless exit/review and recovery of earned progress. Preserve differences in outcomes, efficiency or understanding.
- **Parameters and bounds:** recovery_scope, cost_bound, undo_policy, exit_state.
- **Minimum acceptance:** Normal play, poor outcomes, rescue, exit and save/load; distinguishable correctable results, without offline punishment or permanent soft locks.
- **Counterexample and decision criteria (not run):** Specify parent M14's recovery role and persistent state that is not rolled back. Compare in-place recovery and full reset for the same failure in resources, time and reachable paths, with lawful bounded costs. Rescue/undo cannot duplicate achievements. If the sole benefit is faster retry, use M14; do not create a redundant rule.

### P09 Coupled Regulation Ranges

- **Developer instruction:** Define at least two interacting resource/state dimensions with meaningful ranges, effects at both extremes, legible cues and recovery actions. Trade-offs change with context instead of requiring simple maximization.
- **Parameters and bounds:** state_ranges, coupling, extreme_effect, recovery_rate.
- **Minimum acceptance:** Typical and extreme initial states, multiple policy simulations, readable recoverable trajectories; no universally dominant maximization policy.
- **Counterexample and decision criteria (not run):** State physical/game units, bounds, step size, coupling function, sources and sinks, disturbances and recovery controls. Test boundedness, recoverability, oscillation and dominant strategies across typical/extreme starts, policies and disturbances, recording time horizon and tolerances. Differently named bars are not evidence of coupling.

### P10 Failure Creates Inherited Content

- **Developer instruction:** Separate run state, permanent history and inherited assets. Unlock situations or information from actual causes of failure rather than arbitrary upgrades. Define an inheritance allowlist and restart point.
- **Parameters and bounds:** failure_reason, carry_whitelist, unlock_conditions, repeat_cap.
- **Minimum acceptance:** Early/late failure, success, repeated failure and interruption; stable accurate inheritance; intentional failure farming is not the forced optimum.
- **Counterexample and decision criteria (not run):** Define failure-cause-to-content/state mapping, inheritance allowlist and repetition limits in advance. Compare failure causes and success from the same initial state; independently check inheritance on restart. If farming early deaths is always most profitable or rewards have no causal relation to failure, weaken the claim or classify as ordinary progression.

### P11 Delegation and Coordination Costs

- **Developer instruction:** Assign repetitive work to authorized roles or automation; let the player set budget, limits and exceptions. Make execution observable and reversible or manageable; key strategic decisions stay with the player. Recover from interruption, failure and insufficient resources.
- **Parameters and bounds:** delegation_scope, budget, exception_queue, cancel_policy.
- **Minimum acceptance:** Manual/delegated same-context workflows, withdrawal, concurrency, zero budget and partial completion; no hidden authority escalation or silent costs.
- **Counterexample and decision criteria (not run):** Distinguish player authorization, agent execution and exception approval. For zero budget, revocation races and partial execution, reconcile actual resources and pending tasks. Compare control, outcomes, costs and retained key decisions against manual execution. Without authorization choices, use P14 automation architecture.

### P12 Composition Creates a New Action Grammar

- **Developer instruction:** Build independently usable components or skill fragments; combinations change legal actions, input sequences or transition rules. Define conflicts, disassembly and feedback; at least two combinations should change actual play.
- **Parameters and bounds:** component_verb, composition_predicate, conflict, transition.
- **Minimum acceptance:** Individual components, valid combinations, conflicts and orders; advantages extend beyond numerical bonuses, and partial progression remains playable.
- **Counterexample and decision criteria (not run):** Reuse M06/M20 component, event and combination state ownership. Test only the new action grammar claim (verbs, legal sequences, target sets); compare A/B/AB/illegal combinations with identical content. Multipliers alone belong to M06; do not build a second composition engine.

### P13 Relationships and Identity as Rules

- **Developer instruction:** Define identities, permissions, concrete commitments and relationship memory; map action context to explainably different outcomes. Provide conflicts of obligation, exits or recovery, and fair cues before important choices.
- **Parameters and bounds:** role_permissions, relationship_events, obligation, repair_policy.
- **Minimum acceptance:** Same action under different identities/relationships, obligation conflicts, recovery and saves; no arbitrary locking via a single affection meter.
- **Counterexample and decision criteria (not run):** Construct different legal action sets or causal outcomes in the same scene using visible identity, relationship and commitments. Resolve conflicts by published priority; record repairs or explicitly state irreversible limits. Opaque affection scores or ending text changes alone do not prove relationships act as rules.

### P14 Bounded World Autonomy

- **Developer instruction:** Design discrete world progression, budgets and event queues. Define blocking events, whether they pause time, priorities and fair progress; process events according to an authoritative clock. Separate plans, executed facts and feedback; use idempotent identities and bound cascades/reentrancy.
- **Parameters and bounds:** tick_interval, action_budget, event_priority, max_events, pause_policy.
- **Minimum acceptance:** Zero budget, pause, reload, duplicate triggers and event starvation; log only actual state changes, no fictional offline progress.
- **Counterexample and decision criteria (not run):** Specify logical versus wall-clock time, queue priority/fairness, blocking pause, backlog/budget limits and cancellation. Reissued IDs and snapshot recovery cannot duplicate side effects. Compare pause, fast-forward and offline policies with and without intervention. Without impact on decisions, this is not new gameplay.

### P15 Causally Generated Content

- **Developer instruction:** Generate entities and reachable states from a reproducible world, model or history, then project them into puzzles, testimony, descriptions or collections. Define seeds, constraints, solvability checks and fallback; content is traceable to source state.
- **Parameters and bounds:** seed, generator_version, constraints, retry_budget, provenance.
- **Minimum acceptance:** Diverse seeds, extreme inputs, duplication rate, unsolvable fallback and provenance spot checks; random text is not a real simulation.
- **Counterexample and decision criteria (not run):** Fix generator version, seed, state inputs and reachability-check budget. For known unsolvable seeds, timeout and extreme inputs, return INVALID/UNKNOWN or evidence-backed fallback, not success. Check consistency with underlying source state; finite passing samples do not guarantee validity of every generated item.

### P16 Public Rules and Goal Predicates

- **Developer instruction:** Decouple legal rules, state transitions and success predicates. Use the same transitions for preview and resolution; build a small solver or enumerator to check reachability, unintended solutions, counterexamples and undo.
- **Parameters and bounds:** state_key, goal_predicate, search_budget, preview_policy.
- **Minimum acceptance:** At least one valid solution, invalid and alternative solutions, boundaries and rollback; if uniqueness is required, provide proof or delimit the search. Never match only the designer's action sequence.
- **Counterexample and decision criteria (not run):** Declare legality, existence, uniqueness (if required) and equivalence classes separately. A witness from finite search establishes existence; only exhaustive search or proof establishes impossibility/uniqueness; exhausted budget is UNKNOWN. Test unintended paths, cycles, symmetries and preview/resolution counterexamples against the same rules. Preserve legal creative solutions.

### P17 Teach the Rule Before Testing Transfer

- **Developer instruction:** Sequence safe practice, independent deduction, and structurally different combinations or reversals. Offer layered hints based on visible rules rather than full solutions; design transfer tasks to test understanding.
- **Parameters and bounds:** lesson_sequence, hint_levels, transfer_variant, optional_assist.
- **Minimum acceptance:** First-time players can explain the rule and apply it in an unseen task; copying the tutorial or brute-force guessing alone is insufficient.
- **Counterexample and decision criteria (not run):** Predefine practice and structurally different, same-rule transfer tasks and unassisted/assisted conditions. Record first-time players' strategies and explanations of key rules, not just memorized steps. Success via copying or repeated guesses does not establish transfer. E4 requires actual human evidence; label proxy tests as such.

### P18 Context-Sensitive Economy

- **Developer instruction:** Define needs, uses, timing and supply capacity; determine value from fit, cost and feedback. Provide alternatives and refusal routes for different needs; account for finite resources and trust outcomes.
- **Parameters and bounds:** demand_tags, match_predicates, capacity, opportunity_cost.
- **Minimum acceptance:** Same inventory in changed contexts, scarce resources, refusal and substitution; decisions adapt to demand, without always maximizing price or stereotyping groups.
- **Counterexample and decision criteria (not run):** Specify observable demand signals, value units or multi-objective ranking, capacity and refusal/substitution costs. Fix inventory and compare choice under two genuine use cases/constraints. Ensure differences result from demand rather than hidden scripts or discriminatory assumptions. Always choosing the highest price does not demonstrate context sensitivity; share M08's ledger.

### P19 Player-Created Artifacts as Lasting Rewards

- **Developer instruction:** Let real creation, recording or construction produce an artifact reflecting player choices. Support stable saving, revisiting, version editing and suitable high-fidelity display/export; indicate actual function and provenance instead of replacing the artifact with a badge.
- **Parameters and bounds:** artifact_id/version, state_schema, history, export_profile.
- **Minimum acceptance:** Completion, save, reopen, edit and export preserve content and quality; genuine output, not a screenshot masquerading as an editable artifact; failures do not erase earned progress.
- **Counterexample and decision criteria (not run):** Specify whether the artifact is an editable authoritative model, collection record or irreversible export. Verify round-trip (where applicable), version compatibility, exported pixels/data/precision against source state, and promised progress under partial completion, reload and failure. Display alone may be support; do not claim new gameplay. Sharing is voluntary.

### P20 Accessible Completion and Optional Mastery

- **Developer instruction:** Provide a complete baseline path and optional mastery challenges. Address real input and comprehension barriers with semantically equivalent assistance across feedback, scoring, progress and recovery. Accurately distinguish automatic assistance from player contribution.
- **Parameters and bounds:** assist_profile, completion_predicate, mastery_metric, comparison_scope.
- **Minimum acceptance:** Both assisted and unassisted modes complete the full flow; actual player input and automated assistance are distinguished; advanced scores do not gate the baseline experience.
- **Counterexample and decision criteria (not run):** For the same goal, document full baseline/assisted paths, actual input/automatic contributions and comparison policy, preserving other design and quality baselines. Check operability, comprehension, feedback, saving and settlement. Do not require expert scores for completion. Where applicable, test barriers with actual target users; proxy tests cannot establish accessibility.

### P21 Commitment Windows and Response Rights

- **Developer instruction:** Separate intention, preview, commit, response, settlement and cleanup into explicit states. Define permissions, timeout, cancellation, disconnection and retry. Settle actual resources/events once using unique session/commit IDs. Only response rights that can change settlement constitute player decisions; transaction safety alone is an engineering constraint.
- **Parameters and bounds:** session_id, commit_id, response_deadline, timeout_policy, idempotence.
- **Minimum acceptance:** Interleaved input, late acknowledgement, cancellation, disconnection and duplicate messages; previews do not consume resources; settlement is consistent and rights follow disclosed role permissions (not necessarily symmetric).
- **Counterexample and decision criteria (not run):** Give a decision maker a legitimate choice that changes settlement within a defined response window. Simulate pre/post cancellation, exact timeout boundaries, late/out-of-order ACK, duplicate commit and reconnect. Reject stale intents using authoritative session versions and settle atomically once. Without a response decision, this is transaction architecture; rights follow roles rather than mandatory symmetry.

### P22 Asymmetric Cooperation and Co-Creation

- **Developer instruction:** Define complementary role actions and shared artifacts/state. Build scenarios genuinely dependent on cooperation; allow role swapping, rescue, independent preparation and dropout recovery. Make each contribution visible.
- **Parameters and bounds:** role_verbs, shared_object_owner, rescue_rule, dropout_policy.
- **Minimum acceptance:** Play each role, swap, drop out and recover; both roles have decisions and actions, and neither is forced to spectate.
- **Counterexample and decision criteria (not run):** List role action sets and complementary dependencies; test absence, swapping, contention over shared state, recovery and acceptable solo alternatives. If one role only watches or cooperation only increases throughput, the intended design fails. Make responsibility and contribution visible; assistance must not humiliate participants.

### P23 Time and Accumulation in Form

- **Developer instruction:** Drive explainable changes in form or structure from independent object state and history. Distinguish cosmetic animation from state affecting future actions. Define active/passive evolution, time caps, persistence and stop conditions; do not score actual health, ability or care.
- **Parameters and bounds:** morph_state, growth_rule, time_cap, restore_policy.
- **Minimum acceptance:** Different legal histories from the same start produce visible differences; fast-forward, offline and reload remain stable. Absence produces no false health judgement or penalties.
- **Counterexample and decision criteria (not run):** Specify actual state variables, units, time step, bounds, active/passive updates, clock and restoration rules. Generate reproducible trajectories from differing legal histories, verify separately from rendering. Offline suspension, pause and reload cannot create penalties. Cosmetic differences belong to presentation support; actual decision differences need separate evidence.

### P24 Functional Outcome Validation

- **Developer instruction:** Define success as the actual structure/action meeting its purpose: connectivity, transmission, sustained operation (only when the goal depends on time) or joint goals. Read real state rather than counting parts or UI clicks. Provide breakpoint diagnosis and allow legitimate alternatives.
- **Parameters and bounds:** functional_predicate, connectivity, duration, joint_conditions.
- **Minimum acceptance:** Normal, disconnected, invalid, momentary, unrelated local outputs and unexpected valid solutions; credit actual functional success only.
- **Counterexample and decision criteria (not run):** On the same P16 evaluator, specify units, measurable goals, tolerance, necessary duration, sampling rate, joint conditions and provenance. Static structures may directly verify stable properties without forced waiting. Dynamic goals require joint satisfaction in the same valid state or trajectory. Test just-passing, just-failing, momentary, mutually nonconcurrent and locally disconnected counterexamples; invalid proxies must not pass. Accept different lawful structures.

### P25 Reuse of Repeated Discoveries

- **Developer instruction:** Record identity and attributes at first discovery. Repeats change state only when they offer new sample information, legitimate use or bounded conversion. Handle capacity, variation and limits; allow players to leave.
- **Parameters and bounds:** discovery_key, variation, reuse_cap, conversion_rate, inventory_policy.
- **Minimum acceptance:** Repeats, different conditions, full inventory, complete collections and reload; conservation, no unlimited duplicate rewards, no forced grinding.
- **Counterexample and decision criteria (not run):** Choose the evidence branch (P03: independent new conditions/samples and error) or economy branch (M08/P18: real use, conversion conservation/capacity); validate separately if both apply. Duplicate records cannot increase evidence weight; repeated redemption cannot double-pay. Do not deliberately lower drop rates to force farming; allow stopping when a collection is complete.

## Combined delivery examples (portable prototypes, not tested on existing projects)

- **Precision rhythm input M04 + P06 + P07 + P20:** One authoritative chart defines presses, slides and rests; judgement drives music and visual feedback. Assistance covers scoring and the full track. Test latency, pause/rest boundaries and the complete opening performance before comparing human feel. Precision does not automatically imply bonus damage or numerical rewards.
- **Ocean exploration P01 + P03 + M19 + P25 (optional):** Simple collecting remains complete. Optional observation tools reveal independent evidence at different sites; repeated samples enable comparison or bounded uses. Check tool reuse and controls; players may leave leisurely without compulsory research.
- **Creative construction P06 + P19 + P24:** Real sightlines/connectivity and spatial feedback support different structures; save, reuse, display and export the artifact. Test disconnected cases, alternative valid constructions and recovery while retaining existing visual and export quality.
- **Persistent scavenging M01 + M08 + P04 + P14:** Use actual navigation/repair accounting to balance legible risk; trace objects and logs, and advance world time/events within valid limits. Test early scarcity, fault recovery and cross-save resource conservation; rapid retry must not damage the persistent world.

All parameters and combinations require validation in the specific build. None implies implementation in any source project or demonstrated enjoyment by human players.
