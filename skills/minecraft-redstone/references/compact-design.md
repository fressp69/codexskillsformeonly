# Designing smaller redstone mechanisms

Use this when asked to brainstorm, shrink, simplify, tile or outperform an existing build. Offer original candidates and develop the most promising one into a reviewable plan. A skill cannot contain every redstone discovery; its useful capability is to identify the exact unknown, inspect target-version behavior and test the hypothesis without inventing certainty.

## Define what “smaller” must preserve

Pin the baseline artifact/revision/hash. Record occupied block count, bounding X×Y×Z, required air/sweep space, entity enclosure, loading footprint, service access, capacity, throughput, latency, tolerated input spread and reset behavior. Compare **complete functional assemblies**, not a bare capture core against a stocked cage with loaders.

State the optimization objective: footprint, height, volume, rare materials, number of ticking entities/chunks, build effort, or service frequency. Reducing wolf capacity, omitting a loader, removing walls, or moving the AFK operator off the diagram is a changed requirement, not a demonstrated improvement at equal function. A taller design may be a useful tradeoff even when its volume grows.

For each candidate show baseline → proposed measurements, preserved behaviors, changed assumptions, expected benefit, unresolved risks, and the smallest discriminating check. Do not claim a world record or “smaller than every known build” from a limited search.

## Read the mechanism before packing it

Build a dependency graph containing power paths, update notifications, state memory, movement/adhesion, collision/clearance, entity path and ticket coverage. Annotate edges with direction, GT latency, pulse width and required initial state. Do not reduce a zero-tick mechanism to a Boolean truth table or treat a timing relay as a free piece of wire.

| Detail to resolve | Why compaction can change it | Start here |
|---|---|---|
| Wire connections, strong/weak power, target redirection | A closer conductor adds a new power path or changes a dust connection | [Components](components.md) |
| QC and reevaluation updates | Moving a source one block upward can power a different imaginary consumer | [Timing](timing-and-updates.md) |
| Scheduled ticks and block-event ordering | Same nominal delays can execute in a different phase/order after folding | Exact target code and an observed trace |
| Piston facing, spit versus pull, intermediate moving block | Identical end geometry can have a different movement sequence | [Pistons](piston-mechanisms.md) |
| Slime/honey contacts, immovable blocks, 12-block load | Touching modules become one illegal movement group | [Flying machines](flying-machines.md) |
| Snow layers, partial collision shapes, passenger attachment | A fractional height change moves the projectile outside a capture sweep | [Exact breeze core](exact-breeze-bottle.md) |
| AI target fraction and riding state | Breeze aims at a different fraction of a vehicle-held target's body | [Implementation evidence](exact-build-evidence.md) |
| Edge/level, random slot choice, cooldown and memory | A smaller controller can lose retriggers, select wrong stock or reset differently | [Control](control-circuits.md), [items](item-systems.md) |
| Entity ticking versus block ticking | Stronger loading can destroy the remote's frozen bobber condition | [Chunks](chunks.md), [wolf plan](exact-wolf-cannon.md) |
| Owner, inventory, snapshot state, server differences | A tidy static export can omit the state that made the original operate | Inspect raw artifact and target implementation |

Resolve only details that affect the current design, progressively. For unknown vanilla behavior, read mapped source/data for **1.21.11**, trace caller and callee, and distinguish a source branch from a reproduced runtime outcome. Treat videos, comments and source metadata as separate evidence classes. Add new findings with method names, version, counterexample and test status so the library accumulates useful knowledge rather than unsupported absolutes.

## Generate and compare candidates

Useful moves include sharing genuinely equivalent support, folding a control path while preserving isolation, merging duplicate sensors, replacing bulky state storage with a suitable bulb/latch, separating fast critical timing from slow auxiliary timing, shifting a module inside one entity-ticking chunk, and moving service components out of a constrained aperture. Each is a hypothesis until contact/update/loading consequences are checked.

Prefer a small set of materially different proposals over many cosmetic rearrangements. For each, produce exact changed coordinates or a clearly labeled block diagram, affected block states and a before/after sequence. Preserve an unchanged baseline for comparison. A coordinate search can rule out overlaps/clearance violations; it does not emulate Java updates or prove a zero-tick circuit works.

## Worked brainstorming case: wolf 1.1 loading consolidation

Baseline is the inspected **26×11×29, 980-record** selection with five saved pearl centers. It includes a 10×10 suspended floor, not a proven 100-wolf capacity: only four owned armored wolves are saved. See [exact plan](exact-wolf-cannon.md).

**Candidate, not a working schematic:** retain the remote plate at chunk-local `(15,15)` and investigate fitting the entire wolf chamber into its southeast neighbor C+(1,1). With O.x mod16=2 and O.z mod16=7, moving the chamber module **+2 X, -2 Z** makes its 12×12 wall footprint approximately world-local X=16..27, Z=20..31 relative to C's northwest corner. Its 10×10 floor then lies inside that one chunk.

If all wolves stay entity ticking there and auxiliary controller blocks need only adjacent block ticking, a single owned pearl center in C+(1,1) may replace several loading cells. This could reduce loading components and service footprint while preserving the suspended-floor area. It is a meaningful direction beyond merely shrinking stock.

Unresolved work: define the exact movable module boundary; detect collisions with the retained front pearl cell/portal/control; reconnect the release signal without changing edge/timing; preserve potion coverage, crowding constraints and recovery; confirm the bobber stays in C and C never gains entity ticking during remote operation. Do **not** remove four pearls from the unchanged original: its current floor crosses four entity center chunks. Do not advertise a final block/volume saving until the resulting complete layout is counted.

## Worked brainstorming case: 21-record breeze core

The known artifact is already a small pulse-sensitive core; its selection is 8×4×5 but does not include mobs or a complete service enclosure. Replacing two diamond supports with equivalent conductive full blocks is a **material-cost** candidate, with zero claimed footprint saving. Test equivalent power/support behavior rather than replacing them with glass/honey.

For geometric compaction, preserve the snow/cart/web firing height, string/catcher positions and maximum-spread sweep first. Investigate folding only the upstream control assembly or sharing service enclosure across independent cores. A shorter wire path may still change power redirection, QC or block-event order. Provide a full altered coordinate plan before describing the folded core as buildable, and repeat worst-case shot checks before calling it equally reliable.

## Prove an improvement proportionately

Use offline checks for collisions, signed coordinates, counts, air mask and ticket geometry. Prepare user-run comparisons of startup, first event, sustained cycles, accepted spread, full/empty state, reset and load transitions, scaled to the changed subsystem. Under the repository workflow, the user operates Minecraft; do not launch it or add automated in-game validators unless a later explicit instruction changes that scope.

Report each candidate as **idea**, **specified layout**, **offline checked**, **creator-tested**, or **user-tested**, with exact scope. Preserve failed hypotheses and the observed first divergence when they explain a boundary, but do not turn one failed layout into a universal redstone rule. Deliver an original improved schematic only after the design exists; do not label an unimplemented idea as a compact working replacement.
