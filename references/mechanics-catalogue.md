# Twenty gameplay patterns — source-indexed catalogue

Source: *Game Mechanics That Make Games Fun*, @gognaa, cards 1–20. [Original X post](https://x.com/gognaa/status/2137959034422776174) (source verified via linked secondary references; see [credits and permissions](credits.md)). For independently written developer instructions and prototype tests, use [implementation recipes](implementation-recipes.md). The 20 source-indexed entries are not mutually exclusive; see [classification and deduplication](pattern-taxonomy.md). Titles and example game names identify the source. **Source** lines summarize the illustrative principle and values from the images; **Apply**, **Reject if**, and **Verify** are extensions. Parameters are experiments, not default standards. The example titles are source attributions, not independently verified technical implementations or instructions to recreate them.

Index: M01 Risk and Reward; M02 Press Your Luck; M03 Combo Meter; M04 Perfect Timing; M05 Pick One of Three; M06 Synergy; M07 Hard Counters; M08 One Resource, Two Uses; M09 Telegraphed Danger; M10 Power Spike; M11 Comeback; M12 Closing Space; M13 So Close; M14 Instant Retry; M15 Surprise Reward; M16 Race Your Ghost; M17 Hidden Shortcut; M18 Tension and Release; M19 Tools That Open the World; M20 Systems That Collide.

## M01 — Risk and Reward / 风险与回报
- **Source:** Offer a dependable route and a visibly riskier, more lucrative/faster option; reveal danger and expected payoff before commitment. Illustrative risky gross payoff ~3×, not net benefit. Example: Burnout.
- **Apply:** Define two genuinely viable routes with distinct costs (time, health, resources, uncertainty, skill). Compare expected net rewards, variance and recovery costs over complete loops, not reward multipliers alone. Surface the relevant risk without revealing all surprises.
- **Reject if:** The “safe” path is economically pointless, risk is hidden or damage unavoidable, or players must repeatedly gamble to sustain ordinary play. Risk is optional unless danger is the stated core experience.
- **Verify:** Both routes reach the goal; novice can use safe path; skilled play can justify risk; failure cost is as signaled; neither dominates for all reasonable states.

## M02 — Press Your Luck / 见好就收
- **Source:** Success enlarges a temporary pot; player may secure it whenever eligible or continue at the risk of losing the unbanked amount. Example: Tony Hawk's Pro Skater.
- **Apply:** Separate pending from durable value. Offer a legible bank action at intended decision points. Define increasing upside, probability/skill exposure, loss of pending value only (unless separately disclosed), and atomic settlement. Prevent duplicate bank or loss transactions.
- **Reject if:** Automatic settlement removes the core decision; bank never pays to choose; inevitable failure punishes careful play; meaningful losses or monetization create coercive gambling.
- **Verify:** Bank and continue both have plausible use cases at different states; failure does not corrupt already secured value; repeated clicks/save/load cannot duplicate; players understand what is at stake.

## M03 — The Combo Meter / 连击计量
- **Source:** Success extends a decaying streak and raises a bonus; stronger feedback distinguishes higher streaks. Source suggests starting with a 2 s window. Example: Devil May Cry.
- **Apply:** Define valid actions, expiry clock, reset conditions, multiplier cap or diminishing returns; require varied or substantive actions where relevant. Give legible warning before expiry, sound/visual scaling without obscuring gameplay.
- **Reject if:** Repeating a trivial action or attacking invulnerable targets maintains bonuses indefinitely; pausing or frame rate changes expiry incorrectly; accessibility timing is inflexible.
- **Verify:** Just-before/at/after expiry, rapid repeated events, pause/resume, different frame rates, intended diversity; streak supports the core action rather than distracting from it.

## M04 — Perfect Timing / 精准时机
- **Source:** A normal action still works; a tight, signaled timing band earns an extra effect. Source seed: total perfect window 80–120 ms (example 100 ms), approximately 3× effect. Example: Sekiro.
- **Apply:** Define reference timestamp, window endpoints (total width vs ± tolerance), valid input sampling, latency calibration and feedback for early/late/perfect. Use graded results; reward precision in a way that fits genre and skill, not necessarily damage.
- **Reject if:** Cue is unreadable, latency dominates skill, normal success is worthless, or the mechanic creates an unavoidable accessibility barrier.
- **Verify:** Boundary tests in ms, simulated device latency and real timed input; beginners can succeed normally, practice improves precision, calibrated cues align with judgement.

## M05 — Pick One of Three / 三选一成长
- **Source:** Present a small mutually exclusive upgrade set, ideally three mechanically distinct choices; pause action for deliberation. Example: Slay the Spire.
- **Apply:** Offer choices relevant to the evolving build and future challenges. Use weighted sampling, eligibility and duplicate prevention, preview effects and tradeoffs; consider opt-out/replacement when appropriate. Pause or establish a safe choice state.
- **Reject if:** One choice is always optimal, others are cosmetic increments or incompatible without warning; randomly generated offers can make essential progression impossible.
- **Verify:** Distinct viable builds and situational preference changes; no invalid picks; forced low-quality offer and exhausted pool handled; restore the exact offer on reload if needed.

## M06 — Synergy / 协同增益
- **Source:** Interacting effects create a combined result larger or more interesting than isolated parts. Source suggests 1–2 tags per upgrade and cross-tag reactions for roughly one-third of upgrades; some multiplicative effects. Example: Balatro.
- **Apply:** Define tags, trigger predicates, modifier order (additive/multiplicative/overrides), stacking policy, duration and chain resolution. Let rare high-power builds feel dramatic while preserving distinct viable paths and pacing.
- **Reject if:** Balance flattens every identity; one ubiquitous multiplicative cluster invalidates every other option; uncontrolled recursion, infinite currency or overflow breaks progression.
- **Verify:** A/B/A+B behavior, order as specified (permutations only for commutative rules), repeated triggers, edge combinations, cap and expiry, distribution of viable builds over seeds. Prefer emergent functional effects over multiplier-only spectacle.

## M07 — Hard Counters / 克制关系
- **Source:** Strength is contextual: distinct types counter each other; clear silhouettes/identities and mixed groups encourage adaptation. Source illustrates a 3-type cyclic counter. Example: Pokémon.
- **Apply:** Construct an interaction matrix with claims, magnitude and available switching/positioning/tactics. Use soft counters or degree-of-advantage when a hard lock would be unfair; visually convey counter logic without color dependence.
- **Reject if:** Match is decided before any meaningful decision, players cannot acquire counters, or the whole game is forced into a single fixed rotation.
- **Verify:** Each major strategy has a favorable and unfavorable context; disadvantaged player still has meaningful response where intended; mixed compositions vary solutions; no universal best option.

## M08 — One Resource, Two Uses / 一源多用
- **Source:** Two valuable actions compete for one limited stock, e.g. recovery vs offensive ability; replenishment through meaningful play. Example: Hollow Knight.
- **Apply:** Explicit stock/flow ledger (sources, sinks, capacity, spending priority), state-dependent opportunity cost, legible costs, emergency fallback. Generalize to energy, inventory slots, time, crew, attention or action points.
- **Reject if:** Passive waiting always beats engagement; one sink is strictly superior; inability to acquire resource creates a permanent softlock or punishes low skill into a death spiral.
- **Verify:** Spending is atomic and conserved; both uses chosen in sensible situations; zero/fill/cap and recovery scenarios; simulate long sessions and resource starvation.

## M09 — Telegraphed Danger / 危险预告
- **Source:** Separate windup, active strike and recovery; identify attack through readable pose/cue and give a response opening. Source suggests windup ~0.6 s, fast strike, distinct recovery. Example: Punch-Out!!.
- **Apply:** Model tell → active hazard → recovery, synchronized animation and collision, response options, input latency budget and cue differentiation. Use audio/visual/haptic signals where appropriate. Adjust timing to context; surprise can be fair only if its rules are learnable.
- **Reject if:** Identical early tells demand incompatible immediate responses; hitbox leads cue; obstacles hide the information; there is no achievable counterplay.
- **Verify:** Test cue readability, overlap, occlusion, windup/strike/recovery boundary, different devices, first exposure and repeated exposure. Confirm failure explanation is accurate.

## M10 — The Power Spike / 短时力量反转
- **Source:** Contrast baseline vulnerability with a brief dominant state, clearly warn when it ends. Source example 10 s buff, last 3 s warning. Example: Pac-Man.
- **Apply:** Make changes tangible in available verbs, enemies/system responses and state, not just bigger numbers. State acquisition, duration, stack/refresh and cleanup rules; tune rarity/contrast.
- **Reject if:** Always available, required to make normal play enjoyable, or end transition produces unavoidable failure. Avoid gratuitous flashing; offer alternate cue.
- **Verify:** Full acquisition-to-expiry transition; pause/time scaling, multiple pickups, interruption/save; measurable contrast and meaningful cooldown without making baseline tedious.

## M11 — The Comeback / 追赶机制
- **Source:** Grant a trailing participant an opportunity proportional to deficit; reduce assistance as gap closes; never guarantee victory. Example: Mario Kart.
- **Apply:** Measure meaningful deficit (not rank alone); choose bounded opportunities, visible rule/eligibility and cooldown/hysteresis. Preserve leader achievement and room for skill; mode-specific transparency or opt-in/disabled for ranked contexts.
- **Reject if:** Deliberate underperformance is optimal, invisible leader nerf feels arbitrary, or assistance cancels skill or ends abruptly when passing a threshold.
- **Verify:** Equal/large gap, oscillation, late match, deliberate sandbagging; trailing player can use help well or poorly; opportunity doesn't guarantee outcome, fair leader can still win.

## M12 — The Closing Space / 收缩行动空间
- **Source:** Begin with freedom to explore, then narrow viable space in announced stages to encourage resolution. Source: five stages, 30 s warning, progressively stronger outside penalty. Example: Fortnite.
- **Apply:** Model safe-space geometry or analogous shrinking option/time budget. Provide reachable routes and warning before each contraction; calibrate travel time plus reaction and obstruction margin. Preserve meaningful endgame options.
- **Reject if:** Hazard arbitrarily eliminates participants, unreachable safe areas spawn, exploration is the central relaxing fantasy, or static geometry restricts accessibility.
- **Verify:** Reachability from legal starts under expected mobility, warning fidelity, stage boundaries, pathing/obstacles, multiplayer synchronization and end conditions. Compare hazard-only failures vs intended decisions.

## M13 — So Close / 真实的接近成功
- **Source:** After failure, show actual progress, objective and personal best where meaningful. Example: Cuphead.
- **Apply:** Use comparable progress (checkpoint, completed objectives, validated distance, health or time with defined denominators). For non-linear progress show milestones/current state rather than a misleading percentage. Provide retry/exit with no coercion.
- **Reject if:** Simulated false near-misses, ambiguous metrics, success proximity used to pressure spending/compulsive play, or repeated losses surface nothing learnable.
- **Verify:** End state matches game record at early/late failure, personal best same mode/build, goal boundary; feedback is honest and actionable, can be skipped.

## M14 — Instant Retry / 低摩擦重试
- **Source:** Remove needless menus/loading; restart near failed challenge, cleanly reset. Source suggests under 1 s and one action. Example: Super Meat Boy.
- **Apply:** Snapshot or reconstruct the attempt boundary; reset state, timers, RNG policy, transient UI, physics, sounds, subscriptions, objects and input buffers; preserve only declared meta-progress. Allow pause/exit. A longer reset may be appropriate for deliberate high-stakes/permadeath play.
- **Reject if:** Retry bypasses an intentional irreversible consequence, player loses useful feedback, or hidden state leaks/duplicate listeners change later attempts.
- **Verify:** Measure input-to-playable latency (p50/p95 or samples); compare reset state hash/invariants, repeated retries, mid-transition input, save consistency, no memory/listener growth.

## M15 — The Surprise Reward / 非付费惊喜奖励
- **Source:** Frequent modest earned rewards, occasional substantial discovery, short reveal; source seed ~5% rare, guaranteed by 30 chests, ~2 s reveal. Source explicitly warns against real-money surprise sales. Example: Vampire Survivors.
- **Apply:** Only use earned, non-monetized, bounded surprises supporting curiosity and variety. Define distribution, reward budget, duplicate handling, accessible reveal skip, optional drought protection. Essential progress remains predictably attainable. Consider fixed milestones or discovery instead of randomness for vulnerable or young audiences.
- **Reject if:** Paid chance, gambling-like purchase pressure, deceptive odds/near-misses, scarcity/FOMO, compulsive reveal loops, or luck gates learning/essential progress. Do not optimize for compulsive repetition.
- **Verify:** Seeded sampling with enough trials and reported uncertainty; guarantee counter/reset/persistence; economy distribution and worst drought; reveal skip yields identical result; no purchase path or progress predicated on luck.

## M16 — Race Your Ghost / 与自己的记录竞争
- **Source:** Replay personal best transparently and non-colliding, show live gap. Source seed 20 Hz position/rotation recording. Example: Trackmania.
- **Apply:** Capture timestamped input or poses against versioned level/rules, use interpolation/resampling for presentation and authoritative comparable checkpoint times for live gap. Store comparable mode/device settings as appropriate; opt-in display, non-distracting ghost. For rhythm or puzzles compare score/step/timing trace instead.
- **Reject if:** World-best baseline is unattainable, old-version ghosts mislead, ghost alters physics, or comparison undermines intrinsically relaxing/expressive play.
- **Verify:** Playback aligns with recorded checkpoints, no collision, variable frame rate, branched route, corrupted/incompatible record, true personal best update and live delta sign.

## M17 — The Hidden Shortcut / 有线索的捷径
- **Source:** Hint a faster alternative path; discovery and execution reward attention/skill. Source seed one per level, ~10–15% time saving. Example: Super Mario Bros.
- **Apply:** Give observable environmental clue(s) and route tradeoff; verify expected time savings including likely mistakes, or substitute meaningful cost reduction/discovery benefit. Main route remains enjoyable.
- **Reject if:** Only datamining/luck reveals it, shortcut skips essential teaching/corrupts state, main path becomes pointless, or path is required but presented as secret.
- **Verify:** Solvable without spoilers by some target players, no progress flag break/softlock, normal path accessible, measured savings and discoverability data.

## M18 — Tension and Release / 张弛节律
- **Source:** Alternate peaks and breathing space; plan cadence and often build toward a climax. Source seed 20–30 s real rest after major conflict. Example: Left 4 Dead.
- **Apply:** Sketch intensity over time (cognitive, motor, emotional demand, stakes, sensory load). Vary peak type and intensity; include true rest/agency, optional scenic or reflective moments. Not every peak must escalate; choose cadence that fits story and accessibility.
- **Reject if:** Constant intensity becomes noise, rest is compulsory dead time or masks grind, or every calm interval is interrupted.
- **Verify:** Trace encounter/intensity states and observed player experience; check rest is safe when promised and boundaries are readable, interruption/save safe, no excessively fatiguing stretches.

## M19 — Tools That Open the World / 能力解锁世界
- **Source:** Foreshadow inaccessible spaces, later grant a reusable capability, route player past earlier opportunities. Source seed three sites opened by one tool, useful in ordinary play. Example: Metroid.
- **Apply:** Capability predicates, not one door/item script; integrate with space, obstacles, puzzles or information. Map preview → acquisition → practice → revisitation → new uses. Support player memory with diegetic landmarks or optional notes.
- **Reject if:** Tool used once as a disguised key, backtracking is empty, gate unclear, sequence break destroys required state, or acquisition removes rather than expands decisions.
- **Verify:** Multiple distinct contexts, useful normal application, earlier and later routes reachable, save/load ownership, no softlock on alternate routes, genuine player recognition.

## M20 — Systems That Collide / 系统涌现
- **Source:** Apply consistent reusable interactions across world and entities; new elements connect to existing ones (source suggests at least two connections); retain fair clever solutions. Example: Breath of the Wild.
- **Apply:** Model properties, local and global rules, trigger/action and scope; define deterministic effect order, repeated-event policy, energy/resource bounds, loop termination, save and observability. Exceptions must serve intentional fiction or fairness and be learnable. Seek interacting systems rather than scripted if-else for each encounter.
- **Reject if:** Every surprising solution is blocked, invisible exceptions contradict learnt rules, or emergent exploit corrupts economy, multiplayer fairness, progression, security or performance.
- **Verify:** Pairwise and chain interactions, cross-entity consistency, novel scenarios not authored by designers, conflicts/reentrancy, budget, persistence, reproducible behavior and multiple valid solutions. Keep creative exploits that fit the rules; fix defects that break them.
