# Cobblestone, stone and TNT harvesting

## Choose the generated block and collected item separately

| Interaction/output goal | Required distinction |
|---|---|
| Lava stream meets water | Can generate cobblestone; do not accidentally expose a lava source to water and consume it as obsidian. |
| Lava flows downward into the appropriate water interaction | Can generate stone; orientation and fluid updates matter. |
| Mine stone without Silk Touch | Collected output is cobblestone. |
| Mine stone with Silk Touch | Collected output is stone. |
| TNT harvests generated stone | Does not confer Silk Touch; use the actual stone loot behavior rather than calling the drops stone. |
| Need stone without Silk Touch | Smelt cobblestone; add fuel, furnace throughput and extraction. Smooth stone requires a further smelt. |

Evidence: [generator principles](https://minecraft.wiki/w/Tutorial:Cobblestone_farming), [Mojang on stone harvesting](https://www.minecraft.net/en-us/article/block-week-stone), [stone](https://minecraft.wiki/w/Stone). For a target-version edge case inspect the registry loot table, not a video that loosely calls cobble “stone.”

## Manual and assisted mining

The lowest-cost start is a contained water/lava cell, protected sources, a repeatable mining position and a pickaxe. Leave room for item recovery and a backstop behind the target so missed clicks do not destroy essential blocks. Source protection and lava-loss prevention matter more than a large generator count.

A piston-fed station relocates freshly generated blocks into a mining line. It still needs a player to break them; power does not make a piston a mining tool. Keep each push line within 12 blocks and provide a stop condition before it jams. Choose a mining cadence compatible with generation, routing and tool speed. Haste/Efficiency, enchantments, item collection and durability change practical output; do not promise instant mining from material count alone.

For an exact build, supply fluid **source versus flowing** positions, supports/walls, excavation, mining position/aim, regeneration behavior and recovery after a source is lost. The small raw cell is a good first troubleshooting fixture before attaching a clock.

## TNT-powered variant

Subsystems: fluid generator → piston delivery/buffer → blast chamber → collection → storage. A TNT duplicator produces primed TNT entities while retaining a source TNT block under a particular update exploit; it does not fill a chest with duplicate TNT items. Verify server permission and implementation. Paper/fork settings and alternate redstone implementations can alter the design; see [version notes](java-1.21.11.md).

Time delivery so the intended block mass is present at the blast and critical pistons/fluids/collectors survive. Preserve the proven duper orientation, activation edge, chamber dimensions and TNT position. A dispenser-fed alternative consumes TNT and requires its own checked spawn position and timing; replacing the duper with a dispenser at an approximate coordinate is not a verified conversion.

Generated rate is not usable output rate. Account for blocks outside the effective blast area, item destruction, collection throughput and full storage. Shutdown should inhibit new feed/priming while allowing the supported last cycle to clear; do not strand a live TNT entity by arbitrarily cutting feedback or unloading a chamber.

## Existing design study

[ilmango, Simple Automatic Stone Generator 1.13/1.14](https://www.youtube.com/watch?v=vsWm6F9Ggc4) is the original source behind many later high-output cobble tutorials. Its title advertises historical 120,000/h operation; the age and naming do not establish 1.21.11 item output or compatibility. A later [Forger tutorial](https://www.youtube.com/watch?v=ixXQmUxBN-Y) labels a compact variant for 1.21.11 and credits ilmango. Both are indexed creator/tutorial leads here, not schematic inspections or reproduced benchmarks.

Acquire the specific versioned layout before giving exact delays, duper substitutions or a bill of materials. For a user asking for a small easy farm, prefer the manual cell or a smaller validated generator when industrial output is unnecessary.

## Diagnose

- **Obsidian replaces the source:** water contacts the lava source instead of the intended flowing interaction; restore containment/order.
- **No regeneration:** wrong fluid levels, blocked flow, source removed or clock faster than delivery.
- **Pistons stop:** push length, obstruction, accidentally stuck blocks, QC or unloaded parts.
- **Duper moves but no TNT:** exploit patched/disabled, wrong update order or missing exact rail/coral/minecart state.
- **Chamber explodes:** compare the first failed block position and fuse/arrival stage; do not add more shielding without tracing the cause.
- **Need stone but receive cobble:** correct the harvest route, not the water/lava generator's clock.

User tests: one regeneration, sustained manual/assisted collection, chosen harvest output, smallest supported TNT run if applicable, full-buffer stop, shutdown/restart and loader coverage.
