# Practical material-farm selection — Java 1.21.11

Research updated 2026-12-18. Choose for the requested material and progression stage. A compact machine can still be expensive to populate, fuel or maintain. The judgments here compare engineering effort, not universally ranked creator builds.

## Ask what output actually matters

Identify material, steady versus occasional demand, manual/AFK preference, available villagers/mobs/Nether items, exploit policy and server implementation. Distinguish a generated block from its harvested item. For wood, distinguish planks/sticks/fuel from a particular log species. For wind charges, distinguish inventory ammunition from stationary projectile entities.

When the user says easy, prefer a basic manual or small automatic module unless their demand requires a larger build. Do not start with an industrial TNT chamber just because its advertised rate is higher. For an exact build obtain the actual layout and provide supplies, placement, initialization, operation and recovery; links alone are not a complete setup.

## Progression and tradeoffs

| Goal | Low-cost start | Upgrade path | Hidden dependency | Read |
|---|---|---|---|---|
| Iron ingots | Small Java villager panic farm | Automatic kill/collection; independent modules | Villager transport, sleep and golem detection/spawn geometry | [Iron](iron-farms.md) |
| Cobblestone | One water/lava generator and pickaxe | Piston-fed mining station, then TNT harvesting | Correct liquid interaction, durability or explosion timing | [Stone](stone-farms.md) |
| Stone items | Silk Touch mining station or smelt cobble | Generator plus furnace array | Silk Touch or fuel; TNT is not Silk Touch | [Stone](stone-farms.md) |
| Logs | Manual birch/oak or 2×2 spruce plot | Bone-meal-assisted tree/blast farm | Replanting, saplings, growth clearance, bone-meal supply | [Wood](wood-farms.md) |
| Planks/sticks/fuel | Bamboo when appropriate to the recipe | Piston harvesting, crafting and storage | Bamboo products do not replace every log recipe | [Common farms](common-farms.md) |
| Paper/rockets | Sugar cane rows | Observer/piston modules | Java cane cannot be bone-mealed | [Common farms](common-farms.md) |
| Food/trading produce | Hydrated crop plot | Water-flush or villager harvesting | Replanting, food sharing and mob-griefing behavior | [Common farms](common-farms.md) |
| Pumpkins/melons | Stem plot | Detect fruit and piston harvest | Reserve fruit spaces; do not destroy the stem | [Common farms](common-farms.md) |
| Wool | Sheep with grass | Dispenser shears and collection | Grass access/regrowth, spare shears | [Common farms](common-farms.md) |
| Honey/honeycomb | Bees, hive and flowers | Comparator-triggered dispenser | Bottle/shear supply and bee access | [Common farms](common-farms.md) |
| Fuel lava | Dripstone and cauldrons | More cells and convenient access | Random refill; bucket extraction | [Common farms](common-farms.md) |
| Bone meal | Compost leftovers or skeleton drops | Positive-net moss/composter loop | Net balance after reserve and other consumption | [Common farms](common-farms.md) |
| Gunpowder/general mob drops | Appropriate spawning platform | Specialized, flushed collection | Players, mob cap, spawn-proofing and AFK position | [Common farms](common-farms.md) |
| Inventory wind charges | Breeze kills → rods → crafting | Multiple trial-spawner cycles | Kill credit, player activation and trial cooldown | [Wind charges](wind-charge-engineering.md) |
| Reusable launch charge source | Caged breeze + catcher | Counted storage/release | Mob targeting, exact capture geometry and ticking entities | [Wind charges](wind-charge-engineering.md) |

## Automation classification

Record **generation, harvesting, collection, replenishment and player input** separately. Examples: an observer harvests cane automatically; a TNT tree farm may still need a player planting saplings; a lava cauldron fills passively but normally requires bucket collection. A mining station with a held attack key is not unattended vanilla block breaking by redstone.

Separate three loading cases:

- Player-independent processes such as a suitable Java iron farm can work with adequate entity processing and functioning conditions.
- Random-growth farms can benefit from the post-1.21.5 loading rules; read [version boundaries](java-1.21.11.md).
- Natural hostile spawning, normal/trial spawner activation, and player planting/mining retain their own requirements. A portal ticket does not simulate a player.

For each recommended design record author, exact revision, source, claimed version, reviewed evidence, actual player actions, consumables, approximate effort, loading class, startup/reset and measured versus advertised rate. Rate = collected usable output divided by test time; account for TPS, storage bottlenecks and downtime. Never turn a video's title into a verified 1.21.11 benchmark.

## Build and repair workflow

Start with one working cell and verify its intended output before scaling. Preserve the proven orientation/delays for TNT designs. Include full-buffer behavior, shutdown order and access for recovery. Common dependencies form a chain: iron → hoppers/pistons; crop/mob drops → bone meal; honey/slime → movement modules; bulk blocks → storage. Resolve the weakest stage instead of multiplying the fastest.

Specific mechanics and creator sources are attached to each linked guide. [Research records](farm-wind-sources.md) distinguish full text, metadata, offline code inspection and unavailable artifacts.
