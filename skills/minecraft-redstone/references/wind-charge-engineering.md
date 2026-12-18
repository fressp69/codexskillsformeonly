# Breeze cages, capture, stasis and launchers

Java 1.21.11 research, 2026-12-18. Distinguish source-supported behavior, creator tests and untested adaptations. [Offline target-code record](vanilla-code-study.md) supports the core capture mechanism and data-file distinctions.

**Artifact follow-up:** the creator's Breeze bottle v2 has now been downloaded and decoded. Use [the exact 21-record plan and mob commissioning guide](exact-breeze-bottle.md) and [updated evidence](exact-build-evidence.md). Historical retrieval failures below describe the initial research, not the current availability of file 9572.

## Three different resources

| Resource | How obtained | What storage means |
|---|---|---|
| `minecraft:wind_charge` item | Craft **1 breeze rod → 4 items** | Ordinary inventory/dispenser ammunition. |
| Player/dispenser `wind_charge` projectile | Use/dispense that item | Entity with player-type burst/deflection behavior; not an inventory stack. |
| Breeze `breeze_wind_charge` projectile | Live breeze attack | Entity with a different burst implementation; cannot be collected as the corresponding item by a hopper. |

Recipe verified directly in 1.21.11 data. The distinct entity classes/behavior are also present in its code. [Wind-charge reference](https://minecraft.wiki/w/Wind_Charge), [Mojang 1.21 release](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21).

“Infinite wind charges” in a cage normally means a renewable stream of **attack projectiles** while the mechanism runs. It does not mean infinite captured items, zero storage/processing cost, player-free trial-spawner activation or perpetual operation regardless of source mob/loading.

## Inventory ammunition farm

Use a breeze-producing trial spawner and a kill method that qualifies for rods. The actual 1.21.11 breeze loot table requires player kill credit; the community reference also identifies tamed-wolf kills. A fully environmental kill is not automatically a rod farm. Collect rods and craft the recipe; preserving the mob for attacks is a different system. [Breeze](https://minecraft.wiki/w/Breeze), [breeze rod](https://minecraft.wiki/w/Breeze_Rod).

Trial spawners activate around nearby eligible players and enter a roughly 30-minute cooldown after a completed trial; do not claim normal mob-spawner reset rates or infinite spawning from a loader. Killing, removal and the spawner's remaining tracked mobs affect completion. Use the exact normal/ominous design rather than assuming a cage bypasses trial logic. [Trial spawner](https://minecraft.wiki/w/Trial_Spawner), [Mojang trial-spawner overview](https://www.minecraft.net/en-us/article/trial-spawner).

## A cage and catcher are separate subsystems

1. **Capture/source:** transport a real breeze from a trial chamber and retain it in the selected vehicle/enclosure. Maintain its existence across the intended distance/difficulty/restart conditions; a monster disappearing on Peaceful is not a broken piston.
2. **Target:** provide a supported attack target and line of sight. Breezes attack iron golems as well as players; protect the golem from contact/damage and avoid the golem killing the source. An arbitrary nearby zombie is not an equivalent bait target. [Breeze targeting](https://minecraft.wiki/w/Breeze)
3. **Alignment:** reproduce mob position, head/target height and shot corridor. Vehicle position, snow layers, slab/repeater height and trapdoor/stair collision can change the projectile path.
4. **Detect/catch:** detect each incoming shot or use the exact calibrated timing of a known design. Put the projectile into the relevant stuck state and make the intended piston movement intersect it.
5. **Store/count:** move charges out of the next shot's path where required; count actual successful captures, cap the batch and stop generating once full.
6. **Release/use:** direct the stored entities through a verified deflection/contact mechanism. A piston, slime block or melee/arrow action is design-specific; do not assert that removing the cobweb alone restores a precise launch velocity.

## Why web + piston capture works

In the inspected 1.21.11 implementation, cobweb contact sets an entity's `stuckSpeedMultiplier`. The relevant branch of `Entity.move` consumes that state and sets delta movement to zero; piston-driven moves use this method. The hurting-projectile tick path updates position differently from an ordinary walking entity, so slowing it in a web alone is not equivalent to triggering that movement path. This supports the web-then-piston velocity cancellation explanation, not a blanket claim that every piston impact stops every projectile.

The moving piston has to intersect the actual hitbox at the correct time. A charge with horizontal/vertical shot variance can escape an insufficient sweep. Preserve the catcher geometry and update order; do not replace a zero-tick mechanism with an ordinary pulse based only on average-speed tests. See the code study and case cards below.

## Existing 1.21.11 capture study: brockade

[Catching breeze wind charges with 0-tick pistons](https://www.reddit.com/r/technicalminecraft/comments/1qr9c8o/catching_breeze_wind_charges_with_0tick_pistons/) explicitly identifies Java **1.21.11** in the author's comments. The author uses shot-triggered string rather than a free-running timer, cobweb at the breeze's head and a zero-tick piston sweep; precise source/target heights are part of the layout. Reported extreme-variance testing and “100%” capture are **the author's result**, not our verification. A comment describes a failed reproduction caused by omitting the web. [Creator-linked schematic 9813](https://abfielder.com/Products/ProductDetails.php?id=9813) was not retrieved: the site returned HTTP 403. No coordinates/material count were reconstructed from it.

This yields useful invariants: preserve the web, identify the string event, retain height alignment and verify the full incoming spread. Do not deliver an exact reproduction until its actual artifact is inspected.

## Related designs and what they teach

- **[Breeze bottle](https://www.reddit.com/r/technicalminecraft/comments/1qqcf66/breeze_bottle_super_minimal_breeze_wind_charge/):** same author's earlier tripwire/single-piston stasis concept, with claimed extreme-variance testing. Separate revision from the zero-tick catcher. [Schematic 9741](https://abfielder.com/Products/ProductDetails.php?id=9741) is an uninspected artifact lead.
- **[Breeze-powered elevator](https://www.reddit.com/r/technicalminecraft/comments/1qum9ks/breezepowered_wind_charge_elevator/):** source/target positioning, shot-triggered catching and a bidirectional hopper counter. The author describes a charge count equal to hopper items + 2 **for that controller**. This is not a universal counter offset. [Schematic 9897](https://abfielder.com/Products/ProductDetails.php?id=9897) returned 403 during retrieval. The author's comment that stored charges should persist is an expectation, not a completed unload/restart test.
- **[Bulk static-charge generator and pearl cannon](https://www.youtube.com/watch?v=Gytra3zKudY):** description-level 1.21.2+ study lead for batching charges. Do not transplant its rates, aggression window or pearl calibration into another revision without inspection.

## Storage and release constraints

Entity count has real memory/tick costs; “renewable” does not justify unbounded accumulation. Source-code checks include owner-removal/unavailable-chunk removal paths in the projectile superclass. Verify what happens when the breeze dies, is removed or changes dimension rather than promising immortal stored ammunition. A stopped projectile and an entity that no longer ticks are different states.

Keep breeze/golem/charge area entity ticking while operating, and separately test quiescent unload, save/restart and owner/source changes. A burst can toggle controls and disrupt the setup; protect against unintended feedback and escaped shots. Player-type charges also have a short initial deflection restriction in the target code; do not assume their fresh-release timing equals breeze projectiles.

For elevators, pearl cannons and arrow acceleration, calibrate actual entity placement, number of released charges, burst location and collision order. Charge count alone is not a universal height/range/damage equation. Validate the landing/impact separately from successful capture; use a controlled landing area and the user's chosen test environment.

## Diagnostic sequence

| Symptom | First check |
|---|---|
| Breeze does not fire | Valid target/LOS, AI state, distance, active entity processing. |
| Observer never triggers | Actual string/tripwire state changes; observer facing; projectile path. |
| Charges slow but keep moving | Missing web contact/stuck state or wrong piston intersection/timing. |
| Rare escaped charges | Full shot variance and height/hitbox margins, not just mean trajectory. |
| Counter off by a fixed amount | Captures versus source shots, pipeline charges and controller reset. |
| Stored charges vanish | Source owner/removal, collisions, loading transitions and fork behavior. |
| Launcher fires but lands incorrectly | Release geometry/calibration and target-specific flight, not catcher supply. |

Prepare user checks for one shot, spread extremes, repeat batches, full storage, abort/reset, source loss and unloaded/restart states. Do not label a design lossless or restart-safe from a short successful demonstration.
