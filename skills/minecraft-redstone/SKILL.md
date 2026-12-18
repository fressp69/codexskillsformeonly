---
name: minecraft-redstone
description: Design, compact, explain, build, and troubleshoot Minecraft Java 1.21.11 redstone mechanisms and material farms. Covers exact schematic inspection, original compact designs, components, timing, doors, flying machines, storage, iron/stone/wood farms, chunk loading, wind-charge capture, breeze cages, TNT/arrow cannons, and wolf teleport mechanisms.
---

# Minecraft Java redstone

Target **Java 1.21.11 stable, vanilla behavior** unless the user's environment says otherwise. Treat Bedrock, experimental features, server forks, and later Java releases as separate compatibility targets. This is a researched engineering library, not a claim to enumerate every possible machine or certify every linked schematic.

## Start with the mechanism

Infer known requirements from the request and project before asking questions. Establish the aperture/path/output, survival versus commands, exact server implementation, allowed exploits, space, throughput, and whether it must run without players. For repairs, obtain the relevant layout or schematic, orientation, symptom, and last working state. Continue useful analysis while missing details are resolved.

Read [version boundaries](references/java-1.21.11.md) for version-sensitive work, then only the relevant references:

| Task | Reference |
|---|---|
| Power, components, inputs, sensors, outputs | [Components](references/components.md) |
| Pulses, tick phases, QC, BUD, update order | [Timing and updates](references/timing-and-updates.md) |
| Loaded/unloaded chunks, remote operation, loaders | [Chunk engineering](references/chunks.md) |
| Logic, clocks, memory, counters, sequencers | [Control circuits](references/control-circuits.md) |
| Doors, extenders, elevators, moving block sequences | [Piston mechanisms](references/piston-mechanisms.md) |
| Flying machines, sweepers, docks, tunnel bores | [Slimestone](references/flying-machines.md) |
| Sorters, item transport, crafters, brewing/farm integration | [Item systems](references/item-systems.md) |
| Common easy farms; choose by cost and actual player involvement | [Farm selection](references/farm-selection.md), then the linked iron, stone, wood or common-farm guide |
| Breeze cages, captured wind charges, projectile stasis and launchers | [Wind-charge engineering](references/wind-charge-engineering.md) |
| Orbital wolf cannons, fishing-rod remotes, pet teleportation | [Wolf deployment](references/wolf-deployment.md) |
| Inspected 1.21.11 schematic placements and commissioning | [Breeze bottle v2](references/exact-breeze-bottle.md), [Wolf Cannon 1.1](references/exact-wolf-cannon.md), [evidence](references/exact-build-evidence.md) |
| Brainstorm or specify a more compact original mechanism | [Compact design](references/compact-design.md) |
| TNT cannons, arrow railguns, orbital systems | [Cannon engineering](references/cannons.md), then [studied designs](references/design-studies.md) |
| Exact simple teaching builds | [Worked fixtures](references/worked-fixtures.md) |
| A broken mechanism or acceptance plan | [Troubleshooting](references/troubleshooting.md) |
| Provenance, further study, refreshing facts | [Source ledger](references/sources.md) |

## Engineer the build

1. Decompose into input → state/control → actuator → reset/feedback. State what each interface accepts: level or edge, pulse width, polarity, latency, and ready/busy behavior.
2. Write the sequence before packing blocks. For each transition identify moved blocks/entities, required clearance, power paths, and required chunk processing. Separate desired logical ordering from a verified implementation's tick schedule.
3. For a buildable deliverable, provide origin and axes, block IDs/states/facings, layers or coordinates, material counts derived from the actual plan, wiring/support blocks, initialization, operation, and reset. Label interface-level plans as such; never imply that an unwired block arrangement is a complete automatic machine.
4. For an existing complex machine, obtain the creator's exact revision and schematic/manual. Preserve orientation, origin, subchunk alignment, dependencies, inventory contents, and entities. Explain subsystems and derive changes from the actual artifact; do not invent a coordinate-perfect reconstruction from a thumbnail or title.
5. Check early retrigger, stuck sensor, overflow, obstruction, partial unloading, owner logout, and server restart. Include recovery suitable for the actual machine.

When the user asks to **build or set up**, do not stop at subsystem advice. If the library lacks the complete layout (for example a survival portal loader), retrieve and inspect a suitable creator artifact or develop a fully specified original plan, then deliver placement, supplies, bootstrap and recovery. Disclose an unavailable artifact instead of presenting architecture as a finished build.

Use the user's existing authorization. Do not launch Minecraft, operate the client/server, or add automated in-game acceptance validators under this repository's workflow; prepare checks for the user. Offline source inspection, arithmetic, and artifact checks do not establish in-game compatibility. A later explicit user instruction takes precedence over this local convention.

## Correctness boundaries

- Always label timing **GT** (game ticks) or **RT** (redstone ticks). At normal speed, 1 RT = 2 GT; game time and wall time diverge under lag or altered tick rate.
- Distinguish signal strength, powered block, activation, scheduled tick, block event, and entity movement. A glowing wire does not prove a consumer receives the right edge.
- Distinguish visible chunks, server-loaded chunks, block-ticking chunks, and entity-ticking chunks. Never solve remote entity motion with a border-only loading assumption.
- For 1.21.11, do not prescribe fixed spawn chunks, old camelCase gamerules, or a blanket ban on remotely loaded crop growth. See version notes.
- QC and short-pulse sticky-piston behavior are Java mechanics; they do not make arbitrary simultaneous actions deterministic. Preserve creator orientation until tested otherwise.
- Cannon calibration belongs to a particular revision and payload. No universal TNT count/range formula, guaranteed totem bypass, or compatibility claim from a mirror's version tags.
- Separate generated blocks from collected items, projectile entities from wind-charge items, and a loaded farm from a player-operated one. TNT harvesting does not grant Silk Touch, place saplings, or substitute for every mob farm's nearby-player requirement.

## Deliver and maintain evidence

Lead with the user's build or diagnosis, not a research dump. Explain why it works and offer the smallest useful next experiment. Report what was inspected, calculated, source-supported, and actually tested separately. Original fixtures here are **not in-game verified**.

For a repair, prioritize the first divergence from the expected sequence. Change one cause at a time. For improvements, preserve working interfaces and restart behavior.

`scripts/redstone_math.py` supplies offline chunk coordinates, isolated ticket geometry, and GT/RT timing arithmetic. Run `--help`. It is not a redstone or projectile simulator and does not read or change a world.

`scripts/inspect_litematic.py` extracts complete local placement/layer records from an actual downloaded schematic (requires `nbtlib`). Inspect saved states, inventories, entities and ownership as well as block counts. Use exact downloaded revision/hashes, and distinguish a static snapshot from a survival assembly/reset procedure. Third-party schematic files are not bundled with this skill.

For compact designs, preserve the user's required capacity, performance and reliability. Inspect a pinned baseline, identify critical geometry/timing/loading invariants, propose genuinely different layouts, and develop the chosen one into exact coordinates. Mark novel candidates honestly; do not claim exhaustive redstone knowledge, global smallest size or working equivalence without the corresponding evidence.

When learning a new mechanism, add a design card using [the study template](references/design-studies.md#adding-a-design-study), citing creator/revision, source access date, mechanics learned, and remaining tests. Upgrade evidence only after those checks happen. Consult current primary sources when changing the target version; do not silently transplant this 1.21.11 baseline.
