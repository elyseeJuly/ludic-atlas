# Player Experience Lifecycle / 玩家体验生命周期（V1.2）

## Purpose and scope

Treat the five-stage heuristic (original author unconfirmed; independently adapted) as an experience-diagnostic heuristic, not a proven causal model, universal funnel or additional five mechanics. The stage definitions, mapping, measurement and autonomy guardrails below are extensions. Preserve the intended genre, audience, platform, session rhythm and game direction. A completed story, a one-time puzzle or a short therapeutic/educational/creative experience may succeed without repeat visits or public sharing. Do not classify such intentional completion as churn.

Use four workflow stages in order, then iterate (not the taxonomy responsibility layers):
1. **Experience strategy:** diagnose the stage, player intent and unmet promise.
2. **Design:** inventory and deduplicate against [pattern taxonomy](pattern-taxonomy.md); choose a primary core/derivative intervention, support rules or a simpler repair.
3. **System engineering:** define a complete, coherent state/action/feedback loop and integrate the mechanic.
4. **Evidence:** test the behavior and intended experience, then return to layer 1 if the hypothesis fails.

The five stages are neither mandatory linear steps nor a ranking; one session may traverse several or repeat a stage. Returning players may skip activation or need reactivation after a hiatus. A player may share before finishing, never share, or conclude happily. Separate external discovery/marketing constraints from in-game quality; do not fix an unclear invitation by adding a mechanic unrelated to the actual experience.

## Five-stage diagnostic cards

| Stage | Player's question and intended transition | Typical bottleneck | Possible interventions and supporting patterns (not requirements) | Observational evidence and guardrail |
|---|---|---|---|---|
| S1 吸引 / Attraction | "What is this? Is it for me?" See a truthful, distinctive promise and choose to enter. | Unclear fantasy, generic identity, misrepresented screenshots or confusing first screen. | M17/M19 discoverable possibilities; P06 visible world response, P19 distinctive artifacts. Art, description, preview and navigation may be the better intervention. | Show truthful preview to intended audience; ask what they expect to do, observe voluntary entry among eligible exposures. Guard against clickbait and mismatched expectations. |
| S2 激活 / Activation | "Now I understand; that felt worthwhile." Reach the first meaningful self-performed action and understand why it mattered. | Tutorial overload, unclear affordance, input friction, automatic success without player agency. | M04/M09/M14 where suitable; P06/P17/P20; a short playable introduction, readable feedback, accessible controls. | First-exposure attempt, successful meaningful action, time and assistance to first value, explanation of cause and next option. Guard against skipping comprehension for speed. |
| S3 沉浸 / Immersion | "I want to explore, improve, create or stay with this." Sustain genuine engagement in the intended activity. | Repetition without discovery, one dominant policy, shallow interactions, interruption, fatigue. | M01/M06/M08/M18/M20; P01/P03/P07/P09/P12/P16/P22/P24 as relevant. For quiet play, meaningful observation, sensory feedback and agency may be enough. | Observe full play loops, meaningful choices, alternative solutions, player-reported experience and voluntary stopping; measure friction, not just duration. Guard against forced loops, compulsive play and inaccessible difficulty. |
| S4 留存 / Voluntary Return | "There is something I still want to do, or somewhere I want to return to." Leave comfortably and choose to revisit when appropriate. | Exhausted possibilities, no personally meaningful goal, re-entry friction, lost progress; or intentional completion (not a defect). | M19/M20; P04/P05/P10/P13/P14/P19/P23/P25 according to premise. Use open-ended growth, story/world continuity, persistent creations, clear resumption. | Observe opt-in return in an agreed window, return reasons, recall of goals, save/resume integrity, and satisfaction after stopping. Guard against login taxes, streak loss, fake scarcity, obligatory reminders and manufactured unfinished business. |
| S5 传播 / Voluntary Advocacy | "This experience or result is something I would like to show someone." Enable optional expression and sharing. | Generic outcomes, outputs impossible to preserve, inaccessible export, unclear consent. | M17/M20; P04/P15/P19/P22/P24; shareable player-created artifact, surprising legitimate solution, optional privacy-preserving replay or summary. | Observe unprompted intent, optional export/use by consenting users, and why they recommend it. Guard against incentivized spam, accidental disclosure, forced sharing or treating private play as failure. |

### Stage transitions and diagnosis protocol

1. Specify player segment and context (new/returning, input, accessibility needs, expected session duration, intended ending); define each applicable stage's transition in observable terms. Mark stages not applicable with a reason rather than treating them as deficient.
2. Trace one ordinary journey from discovering the promise to meaningful play, optional rest/exit and possible return/sharing. Locate the earliest high-impact mismatch or later specific problem; do not blindly fix stages in order. If entry is low, distinguish discoverability from poor promise comprehension; if first actions fail, diagnose controls, feedback and instruction before adding content.
3. Record a causal hypothesis with alternatives: "Because [specific friction], [segment] cannot reach [stage transition]; changing [rule/communication/tool] should produce [observable change], without [countereffect]." Separate user report, observed behavior, design claim and inferred motivation.
4. Compare a minimal repair with at least one credible alternative. Select from the mechanisms for a concrete reason, define a complete loop and dependencies, and preserve a quality/autonomy guardrail. UI/presentation, performance, save reliability, or a narrower promise can be the correct fix instead of new gameplay.
5. Predefine a sequential/parallel test: representative first exposure, normal round, pause/stop/finish, return where relevant; optional share only with consent. Use comparable build/scenario/device/starting state and record actual observations, not assumptions. Test beyond the immediate stage where changes may affect downstream experience.
6. Re-evaluate evidence and prioritize by severity, prevalence in the tested audience, confidence and cost. Keep stage-level outcomes separate, not a summed funnel/fun score.

## Measurement and evidence

Apply E0–E4 from [validation.md](validation.md) per claim. E0 proposed transition; E1 verify code/assets/contracts; E2 test reliable actions, persistence, recovery, permissions and metrics; E3 observe input-driven play (identify agent/human); E4 structured evidence from the intended audience, including non-completers and people who opt out where practical. An observed action does not prove motivation; ask neutral questions and preserve contradictory cases.

Use metrics only as descriptive proxies with denominators, meaningful exposure definitions, agreed time windows, build/device/segment, and missing-data notes. For repeated attempts report participant-level and attempt-level quantities separately. Avoid collecting identifiable data or tracking cross-device identities without authorization. Do not infer player demographics, clinical outcomes or psychological states from behavior alone.

| Stage | Optional quantitative proxy (define before collecting) | Complementary qualitative question |
|---|---|---|
| S1 | Intent-qualified voluntary entries / eligible observed exposures; preview comprehension | What did you expect to do? Did the game match that expectation? |
| S2 | Players who complete first meaningful action / exposed first-time participants; distribution of time to first value incl. noncompletion separately | What changed? What would you do next? |
| S3 | Meaningful decision variety, independent solution diversity, interruption/retry friction; duration as context | What made you want to continue, change approach, rest, or stop? |
| S4 | Players who voluntarily return within a predeclared relevant horizon / eligible consenting cohort; separate planned completion, no opportunity and missing observation | When you stopped, did anything make you want to come back? Was it easy to resume? |
| S5 | Optional artifact/export completion / users who elected to try; spontaneous recommendation intention with denominators | Would you show anything to someone? Why or why not? |

Do not set default D1/D7 retention, session minutes, viral coefficient or conversion targets across games. Return intervals depend on genre, session length, completion and real-life context. Design and measure legitimate enjoyment, value, mastery, confidence, relaxation or meaningful expression. Protect stopping/pausing, transparent terms, save/resume, accessible alternatives, privacy and an unpressured exit. Shorter play, no return, no share or low click count can be the desired outcome. Never increase engagement at the expense of the intended experience.

## Examples of applying the framework (hypotheses, not observed project results)

| Illustrative intended experience | Stage of interest | Proposed transition and mechanism choices | Verify / preserve |
|---|---|---|---|
| Relaxed marine collection | S2–S4 | First satisfying encounter; revisit a habitat when curious. P06/P08/P25, optional P01/P03 for players who enjoy deeper observation; P19 personal museum. | Keep simple collecting satisfying; science tasks optional rather than mandatory. Observe an unhurried full session including leaving happily and resuming. |
| Persistent salvage and repair | S2–S4 | First meaningful salvage/repair decision, then curiosity sparked by persistent histories and routes. M08/M19/P04/P14; P05 only where causality design fits. | Check genuine cost/benefit and replay-safe state. Distinguish implementation from proposed causal debt. |
| Freeform garden construction | S2–S5 | First authored scene, sustained iterative craft, revisitable artifact and optional high-fidelity export. P06/P19/P20/P24. | Output reflects the player's real choices; reopening/export preserves approved fidelity. Do not add combat, deadlines or mandatory sharing. |
| Rhythm-based interaction | S2–S3, optional S5 | Hear/see the first actual timed action resolve; explore musical phrasing and voluntary refinement. M04/M18/P06/P07/P20/P24; P19 if authentic player performance can be exported. | Distinguish player contribution from assist; test complete playable passage, pause and true feedback. |
| Observation and evidence-based reasoning | S2–S4 | Make a credible observation, then use evidence to choose further exploration. P01/P02/P03/P17/M19. | Differentiate hypothesis from evidence; optional further discovery, not compulsory daily tasks. |

These are hypothetical design mappings, not claims of actual implementation, return behavior or export. See [case studies](case-studies.md); only an authorized current build and appropriate tests establish project status.

## Compact stage review record

For each relevant stage record: segment/context | promised experience and transition | actual behavior or E0 assumption | plausible cause and alternative | primary and supporting intervention/IDs or non-mechanic repair | expected outcome + countereffect guardrail | test design, denominator/window | observed evidence E0–E4 | status and next action. Use PASS/FAIL/PARTIAL/NOT TESTED/NOT APPLICABLE per specified claim. Include downstream regressions and explicit completion/exit semantics. See [design-audit-template.md](../assets/design-audit-template.md) for the integrated record.
