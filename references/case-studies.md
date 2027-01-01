# Illustrative case studies / 虚构应用案例

These are self-contained design exercises, not disclosures of private games or evidence about existing implementations. All examples are E0 design proposals until tested in an authorized build. Parameter seeds are illustrative; use the actual project's constraints.

| Scenario | Primary intervention and existing rules | Counterexample and restraint |
|---|---|---|
| Marine observation | P03: a player chooses lighting conditions to distinguish raised texture from a flat marking; P02 keeps world facts separate from evidence; existing collection and journal remain the baseline. | One repeated image is not independent evidence; occlusion is unknown, not absence. Let players skip research and keep ordinary collection satisfying. |
| Persistent resource economy | Existing M01 risk and M08 shared stock; P05 adds a read-only alternative branch from a comparable past state, P04 records object history if needed. | Fix exogenous inputs and random streams; never let a preview duplicate rewards, rewrite real history or silently erase intended loss. |
| Freeform construction | P16/P24 share one functional goal predicate (reachability and visible sightline); existing save/undo/export are reused. P20 preserves free creation. | A tile count does not prove connectivity; an unreachable viewpoint does not count. Accept multiple legal layouts and do not add wait timers to static geometry. |
| Timed input | M04: grade actual input relative to the reference time; P06 feedback and P20 assist support it. | A 100 ms symmetric total window means ±50 ms; compensate actual device timing, and avoid turning assist into false achievement. |
| Quiet pause or rest | P07: waiting can change a real decision when timing matters; M18 supports pace with genuine rest. | If waiting changes nothing, it is not a mechanic; rest is valuable without a reward schedule. No forced idle dwell. |

For each scenario, record the existing baseline, causal difference, rejected alternative, normal/edge/failure fixture and expected result before implementation. A pass on an isolated fixture does not validate the whole game. Use E0–E4 definitions in [validation.md](validation.md).

## A compact example: shared resource

A fictional workshop has a common stock of 10 units. Two actions cost 6 and 7 respectively; both have context-dependent purposes. At 10 units each action is individually legal but executing both is not. Simultaneous submissions must use declared precedence and atomic deduction: the accepted action leaves 4 or 3, never a negative balance. Include a deliberate no-resource path or safe finish. Compare strategies in different situations; do not assume the largest cost is the strongest choice.

## A compact example: honest milestone progress

A challenge has three unequal milestones. One completed milestone must not automatically display 33% if the final goal is not uniform. Show the actual completed milestones and their known semantics, next available action, and optional exit. Do not invent a near-miss percentage.
