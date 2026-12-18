# Orbital Wolf Cannon 1.1: inspected Java 1.21.11 assembly

## Artifact identity

Publisher **JSRohio**, [Orbital Wolf Cannon](https://www.abfielder.com/Products/ProductDetails.php?id=10402), **file 10774, revision 1.1**. The publisher reports Fabric testing but does not name its exact build/version. The actual artifact establishes **Minecraft data version 4671**, not a completed runtime compatibility test.

- Downloaded filename: `Wolf_Cannon_1_1_d234f5-from-abfielder.litematic`.
- SHA-256: `d457c42c67768f5029fe49ad7d423db5e4c9546fba2e99bfbc7bbf4ad65a80a7`.
- Litematica v7; internal author `deezalmost34`, internal name `Unnamed`.
- **26×11×29**, 980 non-air snapshot records. This is not the page's older 8×9×17 preview or the separate Shulkr variant.
- Contains 4 saved sitting wolves (health 40, wearing wolf armor) and 5 saved pearls with foreign ownership, plus 4 stocked potion dispensers. It contains no fishing bobber. Use those actual stock conditions when comparing the initial local release; the sanitized helper output does not reproduce every armor/health setting.

Evidence level: creator-reported functional family + inspected target-version artifact + static loading/AI analysis. **Not independently run in Minecraft.** Keep that label when delivering it.

## Get the complete placement record

Download the **1.1** row from the creator page. In Litematica preserve rotation 0 and no mirror. Enable rendering of all regions and compare the exact file hash. Prefer block-only building/pasting; do not import creator-owned wolves/pearls and assume they belong to the player.

For a manual layer-by-layer record, run the skill's offline extractor with a Python environment containing `nbtlib`:

```text
python scripts/inspect_litematic.py <downloaded-file.litematic> --out <new-empty-inspection-folder>
```

It writes **every block coordinate/state** to `placements.csv`, readable layers to `layers.md`, and inventory/entity setup facts to `inspection.json`. It does not modify a world. If `nbtlib` is absent, install it from PyPI into a temporary environment, not by executing anything bundled with the schematic.

All coordinates below are already normalized to the minimum corner **O**; +X east, +Z south, +Y up. Original region pivot `(0,10,28)` with signed size `(26,-11,-29)` is resolved by the extractor. Do not add that pivot again to block coordinates. Saved entity `Pos` uses a different relative convention and is converted by the helper.

### Snapshot counts versus building materials

| Block records | Count | Construction implication |
|---|---:|---|
| Stone bricks / glass | 416 / 112 | Preserve room and service geometry for the initial build. |
| Oak buttons / wall signs / gravel | 100 each | A 10×10 sacrificial floor; signs are a dependency chain. |
| Dust / repeaters / observers | 53 / 21 / 10 | All facings and repeater settings are in the full placement record. |
| Sticky piston bases / heads | 4 / 3 | Four piston items; heads are generated states, not three extra items. |
| Dispensers / comparators / waxed copper bulbs | 4 / 2 / 2 | Preserve comparator modes and bulb memory/arming state. |
| Soul sand / honey blocks / anvils | 5 each | Five owner-supplied pearl chambers. |
| Obsidian / portal cells / bubble cells | 10 / 6 / 10 | Build and ignite the frame; create source water/bubbles, not fictitious portal/bubble items. |
| Oak door halves | 4 | Two complete doors. |
| Wall torches / chiseled stone bricks / plate / redstone block | 5 / 1 / 1 / 1 | Preserve support and trigger properties. |

## Exact chunk anchoring

In the unrotated file the plate is **`(13,6,8)`**. Use an origin whose X/Z satisfy **O.x mod 16 = 2, O.z mod 16 = 7**. This puts the plate at chunk-local **(15,15)**, the southeast corner. Example: O=`(2,64,7)` gives plate world `(15,70,15)`.

The following is a static derivation from the saved positions and inspected pearl ticket rules. C=(cx,cz) is the bobber/plate chunk. Supply your own pearl to each chamber; do not copy another player's UUID.

| Soul sand coordinate | Saved pearl position, translated to O coordinates | Center chunk relative to C |
|---|---|---|
| `(2,6,14)` | approximately `(2.088,9.021,14.498)` | `(0,+1)` |
| `(17,3,5)` | approximately `(17.897,5.952,5.514)` | `(+1,0)` |
| `(17,3,12)` | approximately `(17.545,6.062,12.867)` | `(+1,+1)` |
| `(12,5,26)` | approximately `(12.103,8.160,26.512)` | `(0,+2)` |
| `(23,5,26)` | approximately `(23.557,8.011,26.885)` | `(+1,+2)` |

Each isolated pearl center is entity ticking, its adjacent ring block ticking. Thus these centers keep the wolf chamber active while C receives block processing without being a pearl's entity-ticking center. Any additional player/portal/forced ticket can invalidate that separation. This explains why **loading everything more strongly breaks the remote**. It does not prove every trigger/update edge works on every fork.

The 26×29 selection intentionally spans multiple chunks. Do not apply another upload's “entire machine in one chunk” instructions. The creator's “top left/right” wording is replaced here with compass coordinates derived for this exact revision; rotating it requires a fresh derivation.

## Construction order

1. **Survey:** mark O, the plate chunk boundary and the five centers above. Reserve the entire 26×11×29 volume plus access. Keep other loaders, players and linked portals out of C during remote commissioning.
2. **Structure and circuitry:** follow all records in the generated layers, bottom upward. Place supports before dust/diodes; keep repeaters at their recorded delay (the file's repeaters are delay=4 RT). Preserve the separate controller at Y=2 and upper circuit at Y=9. Do not treat recorded power/observer pulses as commands to force permanent powered states.
3. **Release floor:** over X=13..22, Z=16..25, place stone-brick floor Y=1 and floor oak buttons Y=2. Leave Y=3 air. At Y=4 build wall-sign dependencies, then place gravel at Y=5. Wolves stand at Y≈6; after release they can fall to the lower floor near Y=2. Do not raise that floor, add a water cushion or remove the buttons without reconsidering the release/damage mechanism.
4. **Sign chain:** the chiseled stone-brick support is `(13,4,15)`. The root sign `(13,4,16)` faces south and attaches north to it. In the Z=16 row, signs X=14..22 face east and attach west to their predecessor. For rows Z=17..25, every sign X=13..22 faces south and attaches to the previous row. Do not attach independent signs to the room walls: moving one root must invalidate the whole supporting grid. The controlling sticky piston is `(13,4,13)`, facing south; the saved head is `(13,4,14)`.
5. **Room and potions:** preserve doors/walls/roof from the layers. Four dispensers point down at `(15,8,18)`, `(20,8,18)`, `(15,8,23)`, `(20,8,23)`. Preserve observer directions around them; the saved file includes active observer/triggered states, so let a documented/local commissioning cycle establish a stable state before stocking wolves.
6. **Pearl cells:** build all five soul-sand/water/honey/anvil assemblies exactly. Water above each soul sand must become source water with upward bubbles (`drag=false`). The shown pearl coordinates are observations of suspended motion, not positions to set with `/summon`. Throw your own pearls into each finished chamber and confirm suspension.
7. **Portal:** the frame has interior X=17, Y=6..8, Z=8..9, portal axis Z. Ignite the normal obsidian frame. Do not paste inaccessible portal-cell items or relocate it casually; transient portal tickets matter to the remote.
8. **Entities:** add a small initial group of your own tamed wolves on the upper gravel floor, seated and safely contained. Do not import the four foreign-owned saved wolves as functional stock. Scale only after a complete local cycle and crowding checks.

## Potion stock and arming

The saved dispenser inventories each contain one splash potion in slots 0..5: Strength II (`strong_strength`), Speed II (`strong_swiftness`), extended Fire Resistance, extended Invisibility, extended Water Breathing, Regeneration II (`strong_regeneration`). These are observed contents, not proof every wolf receives all six effects. Dispensers choose occupied slots randomly; pulses do not cycle slots in numeric order. Use deliberate test stock and confirm actual effect delivery/coverage before duplicating this inventory.

Two waxed bulbs store state: `(15,2,7)` is unlit in the snapshot, `(13,9,15)` lit. Comparators at `(16,2,7)` face west/compare and `(13,9,16)` face north/compare. The upper redstone block is `(9,9,13)`. Do not invert a bulb's saved state or remove that block simply to make the machine look idle: it may change the controller phase. Snapshot state alone does **not** establish a verified startup/reset procedure. Commission the local edge/control sequence with empty dispensers and one wolf before arming the remote.

The publisher's operational sequence is: supply pearls, cast onto the wooden plate, depart via Nether, travel at least 64 Nether blocks, return to the Overworld away from the machine, then reel. Treat 64 as the author's starting rule, not a universal simulation-distance guarantee. Preserve a held rod and understand that ordinary ticking beyond 32 blocks discards the bobber. Wait for transient loading to clear and verify the chosen exit does not reactivate C. Logout, death, restarts, rod switching and another player approaching can resemble release.

After release, collect/rebuild the sacrificial sign/gravel floor in the same dependency order, restore the root/armed controller state, replace consumed potions and check all pearls before recasting. The exact automatic reset behavior is not verified here; do not claim this is a permanently reusable radio with no servicing.

## Troubleshooting tied to this file

| Symptom | First checks |
|---|---|
| Immediate trigger while travelling | Plate local `(15,15)`, foreign/own pearl center chunks, transient portal tickets, another player and ordinary bobber range check. |
| Only some gravel falls | Incorrect sign attachment, roots independently supported by walls, added supports or wrong release-piston state. |
| Wolves stand but do not arrive | Correct ownership/dimension, destination suitability and processing; separate ordinary AI from the remote. |
| Wolves remain sitting after floor drops | Actual fall distance/landing, armor/protection, no qualifying damage, lingering constraints; do not assume every visible fall clears sitting. |
| Loader does not work for you | Imported foreign-owned pearls, non-source water, wrong honey/anvil geometry or owner offline. |
| Potions fire once or buffs missing | Inventory depletion, random occupied-slot choice, controller pulse count and splash coverage. |
| Works locally, no remote edge | Wrong ticking class at plate/controller, server changes, unsupported reset/arming state. |
| Paste looks unlike preview | Wrong file 10220 versus 10774, signed extent/origin mistake, excluded region or imported dynamic states/entities. |

Remaining user tests: stable startup, one local release, sign cascade, intended potion sequence, one distant trigger, all five actual owned pearls, recovery and restart. Until these pass, retain the artifact-inspected label rather than claiming runtime certification.
