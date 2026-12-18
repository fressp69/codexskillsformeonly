# Breeze bottle v2: inspected Java 1.21.11 capture circuit

## Artifact and evidence

Creator **brockade**, [Breeze bottle v2](https://abfielder.com/Products/ProductDetails.php?id=9813), file 9572, revision 1.0. The [author's technical post](https://www.reddit.com/r/technicalminecraft/comments/1qr9c8o/catching_breeze_wind_charges_with_0tick_pistons/) explicitly reports testing on Java 1.21.11. The actual file was downloaded through the normal browser download, overcoming the earlier HTTP-client retrieval failure without bypassing a challenge.

- Downloaded filename: `breezebottle2-from-abfielder.litematic`.
- SHA-256: `bfbc0135f717b903dace02ced27cc5ed3058991562948357ae6e663af688bf76`.
- Litematica v7, Minecraft data version **4671**, author `brockade`.
- Selection 8×4×5, **21 non-air snapshot blocks**, no saved mobs, minecarts, inventories or block entities.

This is **author-reported working + artifact-inspected**, not an assistant-run game test. The artifact supplies a capture core, not a complete elevator, counter, release system or populated mob enclosure. The mob setup below distinguishes source instructions from implementation-derived commissioning details.

## Exact core placement

Coordinates are relative to the schematic's minimum corner O. +X east, +Z south, +Y up. Preserve orientation; all unlisted cells within the selection are air. The file's region pivot is `(0,3,4)` with signed size `(8,-4,-5)`; the table below already resolves this to minimum-corner coordinates.

| X | Y | Z | Block and static setting |
|---:|---:|---:|---|
| 5 | 0 | 1 | Glass |
| 5 | 1 | 0 | Glass |
| 4 | 1 | 1 | Glass |
| 5 | 1 | 1 | Snow, **layers=3** |
| 6 | 1 | 1 | Glass |
| 5 | 1 | 2 | Glass |
| 4 | 1 | 3 | Diamond block, conductive support |
| 4 | 2 | 1 | String/tripwire, not disarmed, not attached to hooks |
| 5 | 2 | 1 | Cobweb |
| 3 | 2 | 2 | Ordinary piston facing north |
| 4 | 2 | 2 | Observer facing north: watches string, output south |
| 0 | 2 | 3 | Diamond block, conductive support |
| 1 | 2 | 3 | Sticky piston facing east; **extended in saved snapshot** |
| 2 | 2 | 3 | Its sticky piston head; not a separately obtainable building item |
| 3 | 2 | 3 | Target block |
| 4 | 2 | 3 | Redstone dust; recorded connections north/west |
| 0 | 3 | 3 | Redstone dust on the conductive support |
| 2 | 3 | 3 | Redstone block |
| 3 | 3 | 3 | Sticky piston facing west |
| 1 | 3 | 4 | Sticky piston facing east |
| 2 | 3 | 4 | Observer facing south: output north |

Materials for the core: 5 glass, 3 sticky pistons, 1 ordinary piston, 2 observers, 2 diamond blocks, 2 dust, 1 string, 1 cobweb, 1 target, 1 redstone block and **3 snow-layer items**. Do not count a piston head as an additional item. Replacing diamond with another conductive full block is a proposed cost reduction; keep the inspected material for the initial comparison.

## Assembly and initialization

1. Choose clear space above the ground so external blocks do not contact moving parts. Establish O and compass axes. Build supports/glass first and retain access above the snow cell.
2. Place fixed-facing pistons, observers and target according to the table. Use temporary supports only where needed; remove them from the final air mask. In particular, do not leave an extra conductive block beside or above the zero-tick engine.
3. Place the snow as **three actual layers**, then the string and web. The colloquial “two layers” in a discussion is not authority to replace the file's `layers=3` state. Snow collision height and minecart seating are relevant to shot height.
4. Assemble dust/redstone-block power paths last. The lower east-facing sticky piston has an extended resting snapshot. Its head is created by extending the base, not placed separately. Check direct and quasi-connectivity power and apply an appropriate update during assembly; do not force every piston to retract or replace the engine with a generic observer pulse.
5. Before adding a breeze, compare all 21 records and final air spaces with the schematic. Recorded `powered=false` values describe the saved instant; they are not manually settable switches. The engine's final stable condition must be checked by the user after normal updates.

## Stocking and aiming

The source post describes a centered **minecart-held breeze**, web at its head and an iron-golem target standing on one pointed dripstone. Neither entity, the cart nor the target pedestal is in this `.litematic`. Add those supplies separately. Transport/capture the breeze using a temporary rail approach and remove the temporary track/supports that would change the final cell; do not assume a rail belongs inside the snow/web cell.

Seat the cart centrally over the snow at X/Z `(5.5,1.5)`. Retain the web at `(5,2,1)` and the shot corridor west through the string `(4,2,1)` and catcher. Protect the cart/source and give the golem a stable, non-riding position on the westward centerline. The source post does not provide a saved target coordinate, so the following is an **implementation-derived commissioning target**, not an extracted entity record: golem centered at X/Z `(-1.5,1.5)`, standing on an upward single pointed-dripstone tip in block `(-2,1,1)`, supported at `(-2,0,1)`. Keep the target's body/route out of the circuit and prevent it walking off without blocking the projectile corridor.

Why height matters: inspected 1.21.11 `Breeze.getFiringYPosition` uses breeze Y + half body height + 0.3. `Shoot.tick` aims at the target's 0.3-height point, or **0.8 when the target rides a vehicle**. A golem in a boat is therefore not equivalent to a standing golem at the same feet position. Use the author's arrangement and confirm the source cart seating/target height before claiming this supplemental positioning works. See [the implementation record](exact-build-evidence.md).

For the first user check, admit one shot with a controllable line-of-sight barrier outside the capture corridor, then stop the source. Confirm the projectile is stationary and the engine returns to its intended state before allowing a batch. The barrier and complete service cage are additions to design around the core; their geometry must not enter its air mask. Do not call the 21-block file an already commissioned, escape-proof enclosure.

## Operation and troubleshooting

The string detects actual shots, the north-facing observer supplies the circuit input, and the moving-piston/web interaction cancels velocity. Keep generation bounded; this core has no counted full-storage stop. A downstream release/aligner is a separate machine. Do not sweep away accumulated charges while a new shot is entering unless that timing has been tested.

| Failure | Exact check |
|---|---|
| No detection | String exists at `(4,2,1)`, observer `(4,2,2)` faces north, source/target share the intended shot line. |
| Projectile slows but continues | Web `(5,2,1)` is present and contacted; verify catcher intersection and the original zero-tick engine. |
| Source escapes or height varies | Cart seating, three-layer snow cell, temporary rails, source containment and incoming misses. |
| Shot is tilted | Standing versus vehicle-held golem, target height and cart alignment; do not compensate by randomly changing pulse length. |
| Engine differs after building | Saved lower sticky piston extension, power paths, temporary supports, target conductivity and update order. |
| Very rare misses | Extreme horizontal/vertical shot spread and all relevant hitbox positions; a few captures do not prove the author's lossless claim in your build. |
| Charges later disappear | Source lifetime, collisions, loading and release subsystem; see [wind-charge engineering](wind-charge-engineering.md). |

User validation still needed: one-shot alignment, batches at the actual difficulty, repeated reset, complete added cage, deliberate stop, load/unload and source loss. No live test was performed during this skill update.
