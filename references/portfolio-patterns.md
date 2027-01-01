# Portfolio Patterns (P01–P25)

[简体中文](../zh-CN/references/portfolio-patterns.md)

This collection abstracts design patterns across projects, retaining their relationships to M01–M20 without counting every P entry as a new core mechanic. Consult the [taxonomy](pattern-taxonomy.md) first. P identifies a portfolio pattern, not an evidence level. The public edition contains general design contracts and fictional examples, not internal project records or file locations. Examples are design hypotheses, not claims of implementation, enjoyment, or originality of underlying ideas. See [case studies](case-studies.md).

## Selection index

| Problem | Candidates |
|---|---|
| Observation, inference and puzzle depth | P01–P03, P15–P17 |
| World coherence, memory and long-term change | P04–P06, P14, P23 |
| Non-combat, relaxed play and accessibility | P07–P08, P19–P20, P23, P25 |
| Strategy, economy, replay and identity | P09–P13, P18, P21 |
| Creative construction and collaboration | P06, P12, P19, P22, P24 |

Start with the experience to improve; choose the smallest sufficient set. P01/P02/P03 address learning, information state and falsification respectively. P19 concerns lasting value of artifacts; P24 verifies actual function. P08 concerns low-penalty recovery; P10 concerns inheritance across runs. Do not require every pattern. Fictional examples illustrate general rules, not reproductions of specific stories, characters, levels or assets.

## Pattern cards

### P01 Knowledge as Progression

- **Primary role:** Core candidate; related: M19/P02 (distinctions and rejection criteria in the taxonomy).
- **Experience goal:** Better actions become possible through understanding the world, not simply through levelling up.
- **Implementation contract:** Hold character capability constant while understanding changes strategy; players who already understand can act directly. Use P02 for evidence records if necessary; flags are not understanding.
- **Anti-pattern:** Locking knowledge behind mandatory encyclopedias or quizzes; equating discovery with a click.
- **Acceptance:** Compare novice and knowledgeable strategies in the same situation; verify that observation can establish the rule without reading instructions.

### P02 Separate World State from Player Knowledge

- **Primary role:** System; related: P01/P03.
- **Experience goal:** A fact can carry different degrees of confidence depending on evidence sources and observations.
- **Implementation contract:** Keep world state independent of player knowledge; track source, conditions, inference and confidence. Assign meaningful costs to legitimate direct and indirect routes.
- **Anti-pattern:** Treating unknown as absent or rumors as facts; overwriting acquired evidence with story scripts.
- **Acceptance:** Create saves with the same facts but different knowledge; subsequent actions and cues differ appropriately while facts remain stable.

### P03 Falsifiable Observation Tasks

- **Primary role:** Core candidate; related: P01/P02.
- **Experience goal:** Reasoning can rule out at least one competing hypothesis.
- **Implementation contract:** Provide variable observation conditions, controls or independent evidence. Distinguish positive, negative, invalid and uncertain results; support conclusions with actual observations.
- **Anti-pattern:** Clues that directly supply the only answer; undisclosed observation conditions; treating non-detection as absence.
- **Acceptance:** Predefine two plausible hypotheses; let players choose a discriminating test; check counterexamples and invalid measurements.

### P04 Object Biography and Persistent Memory

- **Primary role:** System; related: P19/P13.
- **Experience goal:** Objects and characters acquire value through their experiences, not rarity alone.
- **Implementation contract:** Stable IDs; significant creation, use, repair, transfer and loss events; separate tradable inventory, collections and irreplaceable records.
- **Anti-pattern:** Same-name objects overwriting histories, sales erasing witnessed events, unbounded logs harming performance.
- **Acceptance:** Repeated transfers, repair, save/load, sale and recovery; identities remain separate and important events remain inspectable.

### P05 Causal Replay and Counterfactuals

- **Primary role:** Core candidate; related: M14/M16.
- **Experience goal:** Revisit decisions to explore causal differences rather than reroll favorable outcomes at no cost.
- **Implementation contract:** Record causality with reproducible initial state, versions, exogenous inputs and random streams. Separate real branches from hypothetical previews. Read-only previews suffice; define retention, rollback and cost only when actual commitment is approved.
- **Anti-pattern:** Swapping ending text only, duplicating rewards on rollback, inconsistent unconstrained timelines.
- **Acceptance:** Change a single action from the same initial state; inspect downstream differences, replay and save restoration.

### P06 Visible World Response

- **Primary role:** Principle; related: M20/M04.
- **Experience goal:** Outcomes happen in the world, not merely in HUD numbers or effects.
- **Implementation contract:** Valid performance, planting, construction and observation inputs produce corresponding understandable environmental changes; visuals and rules share the same source of truth.
- **Anti-pattern:** Identical celebration for success and failure; scoring inconsistent with sounds or physical state.
- **Acceptance:** Inject valid, invalid and varying-intensity actions; trace event → world change → feedback.

### P07 Meaningful Inaction

- **Primary role:** Core candidate; related: M18/M04.
- **Experience goal:** Waiting, silence, rests and preserving opportunities can be choices on a par with active input.
- **Implementation contract:** Define WAIT/rest and valid no-input intervals, cues, time progression and costs; pause is not intentional waiting.
- **Anti-pattern:** Compulsory clicking at every moment, crediting automation as player success, unlimited resources through waiting.
- **Acceptance:** Intentional wait, accidental input, idling and pause/resume produce distinct correct results; waiting has genuine strategic value.

### P08 Gentle Failure and Recoverable Consequences

- **Primary role:** Derivative; related: M14/M13.
- **Experience goal:** Games without death or with low frustration still distinguish choices and outcomes.
- **Implementation contract:** Preserve exploration, correction, rescue and recombination; poor choices incur readable bounded opportunity costs instead of forced reset; allow exit.
- **Anti-pattern:** Identical victory regardless of action, disguised punishment, offline decay, compulsory repeated remediation.
- **Acceptance:** Compare optimal and poor paths; consequences differ and are recoverable; inactivity does not cause pointless loss.

### P09 Coupled Regulation Ranges

- **Primary role:** Core candidate; related: M08/M07.
- **Experience goal:** Some resources need coordination within suitable ranges rather than maximization.
- **Implementation contract:** State vector, target ranges, readable costs at extremes, recovery actions and independent cues; focus on coupling.
- **Anti-pattern:** Static single optimum, concealed penalties for high values, identical bars with different names.
- **Acceptance:** Simulate differing policies and extreme starts; check unbounded dominant strategies and irrecoverable boundaries.

### P10 Failure Creates Inherited Content

- **Primary role:** Core candidate; related: M14/M13.
- **Experience goal:** Starting again creates new questions, knowledge or world changes rather than repeating solved content.
- **Implementation contract:** Define run losses and inheritance allowlist; map actual failure causes to meaningful new events or choices, not guaranteed upgrades.
- **Anti-pattern:** Intentional early failure becomes the optimal farming strategy; inheritance eliminates all challenge.
- **Acceptance:** Compare success, early/late failure and repeated failure; verify inheritance limits and reasons to replay.

### P11 Delegation and Coordination Costs

- **Primary role:** Core candidate; related: M08/P14.
- **Experience goal:** Scaling up permits delegation while retaining key player decisions.
- **Implementation contract:** Specify delegable responsibilities, budgets and stopping conditions; show plans and exception queues; allow revocation or conflict resolution; constrain scale through coordination costs.
- **Anti-pattern:** Removing core player verbs, unrestricted automated action, hidden spending or silent fact rewriting.
- **Acceptance:** Compare manual and delegated execution of the same task, clicks, outcomes and perceived control; test withdrawal, scarcity and interruption.

### P12 Composition Creates a New Action Grammar

- **Primary role:** Derivative; related: M06/M20/M19.
- **Experience goal:** Combination unlocks new ways to decide and act, not merely stacked multipliers.
- **Implementation contract:** Independently usable fragments/components; combinations enable new legal actions, timing or transitions; retain distinct benefits of different combinations.
- **Anti-pattern:** Every combination simply increases damage; fragments are unusable until a complete set is collected.
- **Acceptance:** Verify components and valid/conflicting combinations individually; different combinations materially change completion strategy.

### P13 Relationships and Identity as Rules

- **Primary role:** Core candidate; related: P04/M07.
- **Experience goal:** Relationships, responsibilities and identities change action meaning and permission.
- **Implementation contract:** Ground relationships in specific behavior and commitments; roles have permissions, obligations and conflicts; specify restrictions and recoverable consequences; avoid a single affection score replacing relationships.
- **Anti-pattern:** One affection meter governs everything; forced options or irreversible unannounced locks.
- **Acceptance:** Same actions in different relationships or identities yield reasonable differences; verify conflicts, comprehension and recovery.

### P14 Bounded World Autonomy

- **Primary role:** System; related: M20/P11.
- **Experience goal:** World changes follow understandable rules while players are away or acting, rather than simply waiting for the player.
- **Implementation contract:** Discrete ticks, action budgets, priorities, blocking/processing queues and idempotent settlement; distinguish facts, plans and unexecuted events.
- **Anti-pattern:** Duplicate triggers, starvation, unbounded loops, fabricated offline progress.
- **Acceptance:** Continuous execution, pause, interruption recovery, zero budget and concurrent reentry yield reproducible correct results.

### P15 Causally Generated Content

- **Primary role:** Principle; related: M20/P16.
- **Experience goal:** Levels, records or puzzles emerge coherently from underlying world state.
- **Implementation contract:** Generate state through physics, history or construction before projecting it as puzzles, descriptions or collections; fix seed and generator version, and define reachability and diversity constraints.
- **Anti-pattern:** Random text pretending to be simulation; impossible generated tasks; descriptions contradicting real state.
- **Acceptance:** Check reachability, invariants and repetition across seeds; trace sampled outputs to source states.

### P16 Public Rules and Goal Predicates

- **Primary role:** Principle; related: M20/P24.
- **Experience goal:** Success reflects achieving the actual goal rather than copying the designer's expected steps.
- **Implementation contract:** Decouple transitions, visible constraints and goal predicates; use solving/search/enumeration to examine unsolvability, unwanted equivalences, shortcuts and ambiguity; share rules between preview and settlement.
- **Anti-pattern:** Hard-coded sole action sequence, hidden rules as difficulty, different preview and settlement.
- **Acceptance:** Establish at least one valid path; attempt alternative and invalid routes, boundaries and undo; verify uniqueness only when required.

### P17 Teach the Rule Before Testing Transfer

- **Primary role:** Principle; related: P01.
- **Experience goal:** Challenges apply learned rules to unfamiliar structures rather than repeat tutorials.
- **Implementation contract:** Example → independent practice → combination/reversal → transfer. Change structure, not length alone; hints reveal rules progressively, not answers.
- **Anti-pattern:** Puzzle displays its solution; guessing rules not taught; numerical inflation.
- **Acceptance:** Observe first-time players reasoning without solutions; retest rule transfer in new situations.

### P18 Context-Sensitive Economy

- **Primary role:** Core candidate; related: M08/M07.
- **Experience goal:** Value arises from needs, uses, timing and relationships, not price alone.
- **Implementation contract:** Give both supply and demand understandable needs, preferences, capability and opportunity costs; matches influence future resources and relationships; avoid one mandatory item.
- **Anti-pattern:** Most expensive is always best; forced random matches; stereotyped consumer models based on poverty or group identity.
- **Acceptance:** Hold inventory fixed but change demand; preferred choices should change; test refusal, scarcity and substitution.

### P19 Player-Created Artifacts as Lasting Rewards

- **Primary role:** System; related: P04/P24.
- **Experience goal:** Player-created structures, collections, atlases and evidence records become long-term progress.
- **Implementation contract:** Preserve form, rules, provenance and editing history; connect real uses, display and reuse to the creative process; inspect and export where applicable.
- **Anti-pattern:** Artifacts merely unlock badges; models/records cannot be reused; failure wipes everything.
- **Acceptance:** Complete → save → revisit → edit/display; artifact retains player choices and is not replaced by generic rewards.

### P20 Accessible Completion and Optional Mastery

- **Primary role:** Principle; related: M04/M09/M14.
- **Experience goal:** Completing the core experience and pursuing expert performance are different goals.
- **Implementation contract:** Address input, comprehension and feedback barriers individually; assistance covers the whole loop and distinguishes automatic/player contributions; optional challenges can be tracked separately.
- **Anti-pattern:** One relaxed judgement followed by downstream barriers; hidden high-score gates; falsely crediting automated play.
- **Acceptance:** Complete the same flow with assistance on and off; confirm accessible completion and optional expert optimization.

### P21 Commitment Windows and Response Rights

- **Primary role:** System; related: M04/M09.
- **Experience goal:** Reactive and delayed decisions have explicit legal windows.
- **Implementation contract:** Distinguish intent, preview, commitment, response waiting, settlement and cleanup; define deterministic timeout/cancellation/disconnection/duplicate behavior. One commitment settles once. Without meaningful response choices, this is transaction architecture only.
- **Anti-pattern:** Network and UI advance state independently; stale confirmations take effect; previews spend actual resources.
- **Acceptance:** Interleave commit, cancellation, response and timeout; verify validity and conservation consistently in single-player and multiplayer where applicable.

### P22 Asymmetric Cooperation and Co-Creation

- **Primary role:** Core candidate; related: M06/P11.
- **Experience goal:** Participants cooperate through complementary capabilities rather than duplicate the same task.
- **Implementation contract:** Complementary verbs for different players or entities; rescue, shared intermediate artifacts and exchangeable roles; each contribution remains meaningful and visible.
- **Anti-pattern:** One role can only wait; cooperation is duplicate solo work; rescue punishes weaker participants.
- **Acceptance:** Play each role, test cooperative paths that cannot be replicated alone, and handle absence/disconnection.

### P23 Time and Accumulation in Form

- **Primary role:** System; related: P04/P19.
- **Experience goal:** Long-term cultivation or environmental change leaves traces in individual form, not merely numerical increases.
- **Implementation contract:** Independent state drives dimensions, structure or appearance; active interactions create visible changes; bound time progression; avoid offline penalties and fabricated health assessments.
- **Anti-pattern:** Identical growth curves, login pressure to avoid decay, game scores substituting for actual health or ability.
- **Acceptance:** Apply different legal care/construction histories to the same start; verify explainable morphology, long-term stability and reload consistency.

### P24 Functional Outcome Validation

- **Primary role:** Principle; related: P16.
- **Experience goal:** Construction or operation succeeds when the intended function works, not because part counts or clicks reach a quota.
- **Implementation contract:** Check real connectivity, transmission/data flow, necessary duration and joint goals. Static invariants require no artificial timing friction. Reveal failure points to support debugging.
- **Anti-pattern:** Disconnected components or unrelated outputs count as completion; momentary achievement counts when sustained function is required.
- **Acceptance:** Test working, disconnected, unpowered, failed and unintended but functional solutions against real functional criteria.

### P25 Reuse of Repeated Discoveries

- **Primary role:** Derivative; related: P03/M08/P18.
- **Experience goal:** Repeated encounters contribute understanding, use or organization value rather than worthless clutter.
- **Implementation contract:** Record first discoveries; relate repeats to differences, uses or bounded conversion; enforce conversion limits and conservation; preserve the option to leave.
- **Anti-pattern:** Raising duplicate rates to force grinding, rarity as the only motivation, unlimited redemption.
- **Acceptance:** Test consecutive repeats, full inventory, completed collection and random seeds; choices remain understandable without compulsory grinding.
