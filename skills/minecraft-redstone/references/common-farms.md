# Other easy material farms

Use [farm selection](farm-selection.md) for progression and [item systems](item-systems.md) for transport/backpressure. These are mechanism choices and failure checks, not claims to supply a complete schematic for every row. For a requested setup, develop or retrieve the actual layout before delivering the build.

## Small modules and their hidden costs

| Material | Simple mechanism | Check before scaling | Mechanics source |
|---|---|---|---|
| Sugar cane | Plant beside water; piston breaks upper growth when an observer detects it | Keep the basal plant, suitable planting/water arrangement and item capture. Bone meal does not grow cane in Java. | [Cane](https://minecraft.wiki/w/Sugar_Cane) |
| Bamboo | Preserve the base and harvest upper growth; water/hopper-cart collection | Bone meal works, unlike cane. Identify fuel/stick/plank recipes and output bottleneck. | [Bamboo](https://minecraft.wiki/w/Bamboo) |
| Pumpkins/melons | Stems beside designated fruit spaces; detect fruit and piston-harvest | Do not harvest the stem. Piston-broken melons yield slices, not Silk Touch melon blocks. | [Farming](https://minecraft.wiki/w/Tutorial:Pumpkin_and_melon_farming) |
| Wheat/carrots/potatoes/beetroot | Hydrated lit plot; manual replant or water-flush harvest | A flush is harvesting, not replanting. Villager versions add inventories, sharing/collection and griefing-rule dependencies. | [Crop farming](https://minecraft.wiki/w/Tutorial:Crop_farming) |
| Kelp | Grow in suitable water and piston-harvest above the base | Source-water conditions, maximum growth state and pickup; drying/processing adds fuel accounting. | [Kelp farming](https://minecraft.wiki/w/Tutorial:Kelp_farming) |
| Cactus | Growth broken by neighboring solid obstruction, then collection | Keep valid planting clearance; cactus can destroy dropped items. Small passive modules trade losses for simplicity. | [Cactus farming](https://minecraft.wiki/w/Tutorial:Cactus_farming) |
| Wool | Adult sheep, usable grass, dispenser shears and collection | Sheep regrows after eating; preserve surrounding grass and replace shears. | [Sheep](https://minecraft.wiki/w/Sheep) |
| Honey/honeycomb | Read hive honey level and trigger a dispenser with bottles/shears | Flower/entrance access, bee working time, empty bottles or shear durability. Keep product sorting separate. | [Honey farming](https://minecraft.wiki/w/Tutorial:Honey_farming) |
| Lava | Source above a ceiling block, hanging pointed dripstone, cauldron beneath | Source lava, correct vertical order, clear drip path and random refill. Collection normally needs a bucket. | [Dripstone](https://minecraft.wiki/w/Pointed_Dripstone) |
| Moss/bone meal | Bone meal converts replaceable blocks; harvest/compost outputs | Supply replacement stone and retain enough seed bone meal. Evaluate **net** surplus, not gross compost output. | [Moss farming](https://minecraft.wiki/w/Tutorial:Moss_farming) |
| Bones/arrows/XP | Skeleton spawner collection or natural-spawn farm | Dungeon-spawner activation and natural spawning use different player/distance rules; XP/rare drops need appropriate kill credit. | [Spawner traps](https://minecraft.wiki/w/Tutorial:Spawner_traps) |
| Gunpowder/mixed drops | Dark spawning floors, transport and a grinder | Valid spawn conditions, AFK position, despawning, other players and competing mobs. Loaders do not supply players. | [Mob farms](https://minecraft.wiki/w/Tutorial:Mob_farm) |
| Slime | Verified slime-chunk or suitable swamp design | Seed-specific slime chunks versus biome/time/light conditions; natural-spawn proximity remains relevant. | [Slime farming](https://minecraft.wiki/w/Tutorial:Slime_farming) |
| Slime, potion alternative | Apply Oozing to a suitable stocked mob batch, then kill and process the spawned slimes | Brewing/stock supply replaces slime-chunk search; slimes themselves are immune, so this is not an infinite self-reproducing slime chain. | [Oozing](https://minecraft.wiki/w/Oozing) |
| Cobwebs | Weaving-affected mobs die over suitable surfaces; harvest the resulting webs | Potion cost, valid placement and griefing rules; use a harvest method that preserves web blocks if those are needed for a catcher. | [Weaving](https://minecraft.wiki/w/Weaving), [cobweb](https://minecraft.wiki/w/Cobweb) |
| Eggs/chicken | Eggs collected from adults; dispenser hatchery; optional cooker | Hatch probability, adult/baby separation, kill geometry, crowding and product loss. | [Animal farming](https://minecraft.wiki/w/Tutorial:Animal_farming) |

These broad families remain useful in 1.21.11; linked maintained tutorials can include obsolete designs or later-release additions. Do not import a zero-tick exploit or Bedrock-only trick just because it appears on a tutorial page.

## A subtle wool-farm failure

Java sheep can regrow wool with mob griefing disabled even though the grass block is not consumed. A controller relying on the grass changing to dirt may therefore stop triggering. Diagnose **sheep growth** separately from **observer input** before claiming the gamerule prevents wool growth. Use the current namespaced gamerule identifiers in 1.21.11. [Sheep mechanics](https://minecraft.wiki/w/Sheep)

## Original low-cost lava cell — coordinate plan

Proposed, not in-game tested. +X east, +Y up, +Z south; unspecified cells are air. Materials: 6 stone or equivalent nonflammable full blocks, 1 cauldron, 1 pointed dripstone, 1 lava bucket. Keep the emptied bucket for collecting lava.

| Coordinate | Placement |
|---|---|
| (0,-1,0) | Stone ground support |
| (0,0,0) | Empty cauldron |
| (0,1,0) | Leave air for the drip path |
| (0,2,0) | Pointed dripstone, vertical direction down, single tip |
| (0,3,0) | Stone supporting the dripstone |
| (-1,4,0), (1,4,0), (0,4,-1), (0,4,1) | Stone containment walls |
| (0,4,0) | Lava source, placed after containment |

Place the supporting stone before attaching the dripstone beneath it. Leave access to the cauldron; an optional top cap costs another block. Wait for the randomized fill and collect a full cauldron with the bucket. The source remains; this is renewable lava generation, not an instant water-style infinite-lava pool. Do not diagnose a single slow fill as failure or promise a fixed seconds-per-bucket cycle. Mechanics: [Mojang's Caves & Cliffs notes](https://www.minecraft.net/en-us/article/caves---cliffs--part-i-out-today-java), [dripstone](https://minecraft.wiki/w/Pointed_Dripstone).

## Bone-meal and fuel balance

For a moss or tree-linked loop, record starting stock, bone meal consumed, bone meal recovered, planting reserve and exported products. Only the surplus after maintaining operation can feed another farm. Similarly, drying kelp or processing bamboo for fuel has conversion costs; a fuel loop must pay for its own processing and still leave exportable fuel. Avoid universal net-positive ratios without a tested layout/mode.

For bees, a dispenser with shears/bottles can harvest without the ordinary manual-harvest anger response; mixed dispenser inventories may select an unintended tool. Keep bees alive and able to return to their hive. [Shears](https://minecraft.wiki/w/Shears), [honey farming](https://minecraft.wiki/w/Tutorial:Honey_farming).

For natural hostile farms, choose AFK position, spawning floors and kill/collection as one system. The usual Java 24-block player exclusion and 128-block despawn envelope are not a universal dungeon/trial-spawner recipe. Check the target version's spawning rules, biome, lighting, simulation and multiplayer mob-cap effects. Do not “fix” this with a larger render distance alone.
