# Farm, wind-charge and wolf study ledger

Accessed 2026-12-18; target Java 1.21.11. Read this with the per-topic guides. Sources establish different things: a mechanics page is not an inspected schematic, and an author report is not our live test.

**Follow-up:** normal browser downloads subsequently retrieved Breeze bottle v2/file 9572 and Wolf Cannon 1.1/file 10774. They have now been decoded, with exact placements, source inventories and entity setup recorded in [the current build evidence](exact-build-evidence.md). The 403/missing-artifact statements below record the earlier HTTP-only stage and are superseded for those two files.

## Primary implementation evidence

[Offline target-code study](vanilla-code-study.md) records checksums, official mappings, exact data paths and mapped methods for the supplied 1.21.11 server. It covers stone loot, the wind-charge recipe/breeze loot, web/piston movement, projectile variants, fishing-hook range, wolf release/follow/teleport and pearl tickets. No game binaries or source are bundled.

## Creator designs and practical reports

| Source | What was studied | Evidence limit |
|---|---|---|
| [ianxofour Day 1 iron farm](https://www.youtube.com/watch?v=-oYyJ6jfSPU), [archived FAQ](https://preservetube.com/watch?v=-oYyJ6jfSPU) | Low-material constraints, historical variants, loading/spawn-control troubleshooting | Description/FAQ, no video-frame or artifact reconstruction. |
| [ilmango stone generator](https://www.youtube.com/watch?v=vsWm6F9Ggc4) | Original high-output generator design identity | Historical 1.13/1.14 title; no new-version benchmark inferred. |
| [Forger cobble tutorial](https://www.youtube.com/watch?v=ixXQmUxBN-Y) | Indexed 1.21.11 tutorial crediting ilmango | Version label is a creator/tutorial claim, not our test. |
| [ianxofour versatile tree farm](https://www.youtube.com/watch?v=6xe4I4EqnFw) | Listed modes and TNT tree-farm architecture | Indexed description/title; exact artifact remains to be inspected. |
| [Huge Fungi Huggers upgrade](https://www.planetminecraft.com/project/simple-universal-amp-nether-tree-farm-ianxo4-rates-amp-self-sustaining-upgrade) | Sorting/composting adaptation and claimed resource balance | Upgrade-specific claims; no universal self-sufficiency guarantee. |
| [Alternate Current issue 23](https://github.com/SpaceWalkerRS/alternate-current/issues/23), [alternate duper video](https://www.youtube.com/watch?v=povFs7-MjLQ) | Concrete redstone-implementation compatibility problem/adaptation | Inspect target revision before transplanting. |
| [brockade zero-tick catcher](https://www.reddit.com/r/technicalminecraft/comments/1qr9c8o/catching_breeze_wind_charges_with_0tick_pistons/) | Full post/comments: trigger, web, sweep, variance, explicit 1.21.11 author statement | Author's extreme-case tests, not independently reproduced. |
| [brockade breeze bottle](https://www.reddit.com/r/technicalminecraft/comments/1qqcf66/breeze_bottle_super_minimal_breeze_wind_charge/) | Tripwire/single-piston stasis revision | Text study; no video or schematic inspection. |
| [brockade elevator](https://www.reddit.com/r/technicalminecraft/comments/1qum9ks/breezepowered_wind_charge_elevator/) | Full post/comments: alignment, counter, reset and persistence expectations | Distinguish tested controller claims from speculative unload comment. |
| [Bulk generator/pearl cannon](https://www.youtube.com/watch?v=Gytra3zKudY) | Related batching design | Indexed description only. |
| [JSRohio wolf mechanism](https://www.abfielder.com/Products/ProductDetails.php?id=10402) | Indexed author description/revisions/comments | Ambiguous corner wording; no inspected schematic or confirmed 1.21.11 test. |
| [Chunk-edge rod remote report](https://www.reddit.com/r/Minecraft/comments/1navege) | Claimed lazy/entity-ticking distinction | Community explanation; exact complete remote not reproduced. |
| [Persistent Fishing Rods](https://modrinth.com/mod/persistent-fishing-rods) | Distinguishes an intentionally modified remote from vanilla | Mod behavior is not vanilla evidence; nothing installed. |

Direct retrieval of the public Abfielder pages for artifacts **9813, 9897 and 10402 returned HTTP 403**. No attempt was made to bypass access restrictions. The public indexed descriptions and linked author posts were still useful; do not claim their `.litematic` contents were read. Artifact 9741 is only an uninspected lead. No third-party world, schematic, video or executable is redistributed here.

## Mechanics and reference routes

- Iron: [golem](https://minecraft.wiki/w/Iron_Golem), [Java farm](https://minecraft.wiki/w/Tutorial:Iron_golem_farming).
- Blocks/wood: [cobblestone farming](https://minecraft.wiki/w/Tutorial:Cobblestone_farming), [stone](https://minecraft.wiki/w/Stone), [Mojang stone](https://www.minecraft.net/en-us/article/block-week-stone), [tree farming](https://minecraft.wiki/w/Tutorial:Tree_farming).
- Plant farms: [cane](https://minecraft.wiki/w/Sugar_Cane), [bamboo](https://minecraft.wiki/w/Bamboo), [pumpkin/melon](https://minecraft.wiki/w/Tutorial:Pumpkin_and_melon_farming), [crops](https://minecraft.wiki/w/Tutorial:Crop_farming), [kelp](https://minecraft.wiki/w/Tutorial:Kelp_farming), [cactus](https://minecraft.wiki/w/Tutorial:Cactus_farming), [moss](https://minecraft.wiki/w/Tutorial:Moss_farming).
- Utility farms: [sheep](https://minecraft.wiki/w/Sheep), [honey](https://minecraft.wiki/w/Tutorial:Honey_farming), [shears](https://minecraft.wiki/w/Shears), [dripstone](https://minecraft.wiki/w/Pointed_Dripstone), [Mojang Caves & Cliffs](https://www.minecraft.net/en-us/article/caves---cliffs--part-i-out-today-java), [animal farms](https://minecraft.wiki/w/Tutorial:Animal_farming), [mob farm](https://minecraft.wiki/w/Tutorial:Mob_farm), [spawner traps](https://minecraft.wiki/w/Tutorial:Spawner_traps), [slime](https://minecraft.wiki/w/Tutorial:Slime_farming).
- Wind: [charge](https://minecraft.wiki/w/Wind_Charge), [breeze](https://minecraft.wiki/w/Breeze), [rod](https://minecraft.wiki/w/Breeze_Rod), [trial spawner](https://minecraft.wiki/w/Trial_Spawner), [Mojang 1.21](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21), [Mojang trial spawner](https://www.minecraft.net/en-us/article/trial-spawner).
- Pet/remote: [wolf](https://minecraft.wiki/w/Wolf), [fishing](https://minecraft.wiki/w/Fishing), [rod](https://minecraft.wiki/w/Fishing_Rod).
- Potion-based materials: [Oozing](https://minecraft.wiki/w/Oozing), [Weaving](https://minecraft.wiki/w/Weaving), [cobwebs](https://minecraft.wiki/w/Cobweb).

Maintained pages can contain later releases, old examples and marked-unverified statements. Several were available as indexed excerpts rather than complete pages. Use official target data/source where recorded and preserve creator test scope. No farm/catcher/wolf mechanism in this addition was executed in Minecraft.
