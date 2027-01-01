# Pattern Taxonomy and Deduplication (v1.4)

[简体中文](../zh-CN/references/pattern-taxonomy.md)

The aim is a traceable design toolbox, not a claim to have discovered 45 independent game primitives. The 20 M entries retain source order and attribution; the 25 P entries retain general design responsibilities and relationships. The public edition does not disclose internal project locations. This taxonomy is an engineering decision for this toolbox, not academic consensus or proof of originality or effectiveness.

## Six responsibility layers (not six sequential development stages)

| Layer | Responsibility | Deliverable |
|---|---|---|
| 1 Experience goals | Who should experience what, and what is the bottleneck? | Five-stage diagnosis, core loop, goals and disconfirming evidence |
| 2 Core mechanics / candidates | Rules changing feasible actions, information, decisions, costs or substantive outcomes | Operable transitions and causal distinctions |
| 3 Derivatives | Reuse, constrain, combine or refine existing patterns | Parent pattern and incremental change, without double counting |
| 4 Systems and design patterns | Architecture supporting decisions, shared constraints and experience support | State ownership, interfaces, design invariants |
| 5 Engineering recipes | Adaptable instructions implementing those contracts | Parameters, boundaries, events, recovery and tests |
| 6 Empirical acceptance | Determine whether behavior and experience satisfy the hypothesis | E0–E4 evidence, counterexamples and regression checks |

The four-stage workflow (experience → design → engineering → evidence) still applies. These layers refine responsibilities; M/P denotes provenance, not hierarchy. Do not treat design principles, architecture, feedback or tests as directly additive gameplay.

## Classification and use

1. Inventory existing, planned, partially implemented and runtime-verified rules; locate code, documentation and behavioral evidence. A rule may have multiple tags but should have one primary implementation contract, one authoritative state owner and shared invariants.
2. State each candidate as: under the same initial state and conditions, changing X allows or motivates player action Y, producing observable difference Z. Presentation, restructuring code or adjusting numbers are not automatically new mechanics. Feedback can change information available for decisions, but classify each entry by its primary responsibility.
3. Compare neighboring M/P entries. Merge or reference anything fully explained by an existing pattern. Presentation, parameter or context changes are instances; added constraints or interaction semantics are derivatives; state, feedback, teaching and validation requirements belong to systems or principles. Multiple labels do not increase the number of mechanics.
4. Test the counterfactual: with the change removed and other conditions held constant, does the target experience lose a real difference in action, information or strategy? Specify observable disconfirmation, target audience and why difficulty or cognitive load changes. If unclear, retain an E0 hypothesis rather than force implementation.
5. Resolve material conflicts in favor of approved project design and core experience. Record adoption, reuse, deferral or rejection, reasons and joint tests. Do not mandate risk, scoring, progression, retry, collection or retention in every game.

## M01–M20: source-card crosswalk

M entries intentionally retain source numbering and **are not assumed mutually exclusive**. Roles identify primary responsibilities without changing source attribution.

| ID | Primary role | Smallest distinction / design function | Neighbors and double-counting guard |
|---|---|---|---|
| M01 | Core candidate | Visible risk; choice changes net payoff distribution | M02 accumulates stakes until banking; M08 opportunity cost; P18 context value |
| M02 | Derivative | Voluntarily bank temporary gains or continue with a stake that can be lost | M01 risk family; M03 is not required, and a streak is not inherently a wager |
| M03 | Core candidate | Consecutive valid actions alter later effects, score or strategy | M04 timing precision; display-only counters are feedback |
| M04 | Core candidate | Input error relative to a reference time changes actual outcomes | M09 response cues and P20 assistance are not separate judgement engines |
| M05 | Core candidate | Mutually exclusive offers constrain future build choices | M06 synergy; randomized offers do not require M15 |
| M06 | System | Interacting abilities produce effects unlike their isolated effects | M20 general interactions; P12 specialization changing the action grammar |
| M07 | Core candidate | Context or type reverses relative strategic advantage | M06 synergy; P18 matching; unilateral damage bonuses are not a full counter system |
| M08 | Core candidate | Finite inventory serves competing uses | M01 trade-off; P18 value matching; P09 can be multidimensional without shared stock |
| M09 | Principle | Telegraphs make respondable danger readable and fair | M04 timing judgement; P21 response rights; telegraph and judgement have separate contracts |
| M10 | Derivative | Temporary reversal of power or permission with a defined ending | M19 persistent access; M18 pacing; damage increases alone may not change strategy |
| M11 | System | Gap triggers bounded catch-up opportunity that fades as gap closes | M07/M08 can supply counters; does not win for the player |
| M12 | Core candidate | Legal space or action opportunities shrink by phase | M18 pacing; contraction must materially affect strategy |
| M13 | Principle | Truthfully show comparable distance from goal after failure | M14 retry, M16 comparable history; not another failure mechanic |
| M14 | System | Low-friction retry with explicit reset scope | P08 local recovery; P10 cross-attempt inheritance; M13 failure feedback |
| M15 | Core candidate | Earned reward distribution offers optional surprise | M05 randomized offers; P25 repeat reuse; no compulsory grinding or paid randomness |
| M16 | Derivative | Compete with a personal record under comparable conditions | M13 progress feedback, M14 practice; P05 changes causality rather than replaying a ghost |
| M17 | Core candidate | Inferable alternative path changes traversal cost | M19 tools; M20 emergent paths; not a concealed sole solution |
| M18 | System | Alternating intensity and real rest shape session pacing | M10 local peaks; P07 strategic waiting; natural rest is not necessarily a new rule |
| M19 | Core candidate | New capability changes reachable states or legal actions across contexts | P01 understanding requires no new ability; P12 combination-based capability |
| M20 | System | Consistent general rules produce interactions beyond a single script | M06 synergy; P06 feedback; P14 autonomous execution |

## P01–P25: extension deduplication matrix

Primary roles comprise **10 unvalidated core candidates, 6 conditional systems, 3 derivatives and 6 design/engineering principles**. No claim is made that the ten candidates are independent across game theory or empirically established. Individual projects may give systems distinctive gameplay, but that requires the distinction test above, not automatic promotion.

| ID | Primary role | Smallest distinction / retention rationale | Overlap, boundaries and counterfactual |
|---|---|---|---|
| P01 | Core candidate | Understanding a rule enables different legal strategies at unchanged capabilities | M19 tools/knowledge-flag gates are not pure knowledge progression; success without new abilities is necessary. P02 supports but is not required |
| P02 | System | Separate facts and agent-accessible evidence support different information costs | State architecture for P01/P03; if knowledge never changes decisions, it is only a database |
| P03 | Core candidate | Actively select observations/experiments distinguishing competing hypotheses | P01 learning versus P03 how to test; duplicate data, observation unlocks alone or guessing do not qualify |
| P04 | System | Stable identity and history make value/handling traceable | P19/P13; timeline alone is presentation/persistence; history affecting selection or exchange gives gameplay meaning |
| P05 | Core candidate | Change one decision and recompute downstream causality from the same starting state | M14 reset and M16 replay do not recompute causality; plain undo without comparable causality is not P05. Read-only preview suffices |
| P06 | Principle | Action produces actual state change with perceptible feedback | M20 world response, M04 feedback; changing visuals to fireworks alone creates no mechanic; derive feedback from true state |
| P07 | Core candidate | Inaction is legal strategy under explicit time/opportunity costs | M18 rest is pacing; M04 may judge timing of rests. WAIT must affect results, not idle or pause |
| P08 | Derivative | Local adjustment/rescue in the current world rather than full reset | M14 recovery family; M13 truthful failure information; faster retry alone is M14 |
| P09 | Core candidate | Interacting states favor suitable ranges rather than maximum values | M08 shares inventory; M07 contextual counters; independent accumulating bars do not qualify |
| P10 | Core candidate | Actual failure causes create inherited situations/choices across attempts | M14 reset and M13 feedback do not change next run's world; permanent stat boosts alone are insufficient |
| P11 | Core candidate | Trade-offs between delegation scope, authority, budget and intervention | M08 scarcity, P14 autonomy; automatic backend settlement without granting/revoking decisions is not this mechanic |
| P12 | Derivative | Component interaction creates verbs or legal transitions beyond numbers | M06/M20 parent family; M19 capability access; same composition contract shares implementation/tests |
| P13 | Core candidate | Identity and commitments alter permissions and consequences | M07 need not involve relationships; P04 history supports; reskinned affection scores or choice-free scenes are insufficient |
| P14 | System | Bounded, budgeted autonomous world progression | M20 interactions, P11 delegation; ticks/idempotence alone are architecture without predictable decision effects |
| P15 | Principle | Generate verifiable world state before projecting content | M20 rules, P03/P16 validation; generator itself is not a player verb |
| P16 | Principle | Public rules and actual goal predicate agree, accepting valid solutions | M20 general rules; P24 functional refinement, P17 teaching; evaluator is not a second mechanic |
| P17 | Principle | Apply learned rules to structurally different situations | Teaching/assessment support for P01; repeated questions or higher difficulty alone do not qualify |
| P18 | Core candidate | Explicit needs/uses/timing change value ordering for the same stock | M07 contextual advantage, M08 scarcity; price/rarity ranking alone does not qualify |
| P19 | System | Real player artifacts remain revisitable, editable or usable long-term | P04 history, P24 function; achievements/exports alone are support; actual usable artifacts affect gameplay |
| P20 | Principle | Complete accessible baseline with optional mastery | Cross-mechanic constraint on M04/M09/M14 and others; avoid duplicate rules merely for classification |
| P21 | System | Authorized responder can make a settlement-changing decision before resolution | M04 timing, M09 telegraphs; ACK/idempotence are engineering; without response choice only transaction architecture |
| P22 | Core candidate | Complementary participant verbs require cooperative decisions | M06/M07 ability interaction, P11 delegation; parallel duplicate solo work is insufficient |
| P23 | System | History changes explainable individual form and subsequent action space | P04/P19 memory/artifacts; animation alone is presentation; state/choice differences require evidence |
| P24 | Principle | Validate actual function and joint goals | P16 specialization; share rules and evaluator without counting another core mechanic |
| P25 | Derivative | Repeat encounters produce new evidence or bounded uses in specified conditions | P03 evidence branch; M08/P18 economic branch; random rewards alone are M15, no new use is not P25 |

## Decision record and extension protocol

Record: existing rule/evidence → candidate ID and responsibility → causal distinction or reused parent → primary implementation and constraints → difficulty/load impact and cost → observable disconfirmation → adopt/defer/reject. Project-specific rules need not be forced into this taxonomy. Before adding a P ID, document the minimum distinction, relationships, whether it is a variation or principle, publishable provenance and evidence level. Prefer revision to count inflation. Preserve stable IDs, provenance and historical versions; do not rewrite historical test results. Untested abstractions are E0, code existence alone is E1, and runtime and human experience evidence follow [validation](validation.md).

Run `python3 scripts/check_catalogue.py --self-test` from the skill root. It checks IDs, roles, recipe fields and local references. Update the checker and README with any intentional change to IDs or classification counts. Static checks do not establish rule correctness or experience effectiveness.
