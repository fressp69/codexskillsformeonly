# Minecraft cannon and railgun engineering

These are Minecraft block/entity machines. Classify the payload and revision before recommending a build. An arrow launcher, a TNT cannon, a pearl launcher and an orbital strike system are not interchangeable.

## Subsystems

1. **Control:** target/origin input, accepted ranges, enable, busy, reset and firing schedule.
2. **Supply:** TNT blocks/duplication or consumable feed, payload items, loader traffic and inventory reserve.
3. **Alignment:** reproducible entity position, height, hitbox, ordering and motion before acceleration.
4. **Acceleration:** explosion timing/geometry, piston/slime interactions or another verified in-game mechanism.
5. **Routing/loading:** dimension, chunk tickets, staging/suspension/release and any reception dependencies.
6. **Terminal behavior:** impact/detonation timing, damage or excavation result, residual entities and reset.

Each interface needs its own evidence. A correct coordinate calculator cannot repair a missing loader, altered origin or wrong schematic revision.

## TNT mechanics that affect a build

Ordinary redstone/fire priming uses an 80 GT fuse; explosion-primed TNT uses a shorter randomized fuse. Primed TNT is an entity affected by motion, collision and explosions. Initial conditions are not universally identical merely because TNT blocks occupy a neat grid. [TNT](https://minecraft.wiki/w/TNT)

Separate propellant and payload timing. Record when each entity is created, accelerated and expected to detonate, in GT. A delayed activation is not extra fuse life after priming. Water can protect surrounding blocks in common cannon layouts, but do not treat “in water” as universal immunity for every entity, block or mixed-media explosion arrangement. Obtain the exact chamber design and exposure conditions.

For a simple cannon, tune a known layout's repeaters and charge count in a disposable area before scaling. For a precision design, use its established loading/alignment system and calibrated controller. Same nominal charge count does not guarantee equal impulse when entity positions or explosion order change.

## Arrow railguns

Arrow damage depends on the arrow's speed and damage/critical properties; accuracy also depends on initial position, velocity, collision and trajectory. [Arrow](https://minecraft.wiki/w/Arrow)

Specify arrow source (bow versus dispenser or another permitted source), capture/alignment method, acceleration mechanism, release timing and test target. Inspect the **1.21.11 implementation or version-tested design** before applying velocity/damage limits from another release. Do not promise infinite damage, a fixed number of totems bypassed, or universal invulnerability-frame bypass. Separate aim error, projectile collision and actual damage as different tests.

High speed does not prove accurate hit registration. Inspect arrival position and collision before adding more TNT. A railgun that launches arrows successfully may still miss the intended hitbox or behave differently against armor, shields, multiple targets and server plugins.

## Orbital TNT systems

Treat “orbital” as a design family, not an engine feature that automatically keeps the target loaded. Trace how the specific machine delivers its payload over distance: accelerator, calibration, chunk transition, possible suspension, loader and final release. Acquire the original schematic, control panel, loader and matching controller/manual as one versioned set. See [studied designs](design-studies.md).

Before producing a firing solution record exact schematic origin (not player's feet), variant, orientation, dimension, target X/Y/Z, payload mode, magazine/channel selection and control encoding. Portal conversion is only a coordinate relationship; actual portal linking still needs verification. An Excel workbook or web application belongs to its particular cannon model.

## A staged user test plan

1. Verify schematic integrity, required entities/inventories, orientation and documented alignment without running the firing cycle.
2. Exercise control/reset and loader refresh independently where the design provides a supported procedure. Do not remove arbitrary TNT or disconnect feedback from an unfamiliar circuit; doing so can invalidate its timing.
3. In a disposable copy, run the design's documented smallest supported payload and nearby calibration target. Some advanced systems have a minimum target distance; do not assume point-blank is supported.
4. Compare predicted and observed origin, stage timing and impact location. Keep a residual table for positive/negative X/Z, different Y and different ranges.
5. Validate repeatability, reload, maximum supported payload, owner departure and restart separately. Stop and reset on the first unexplained divergence; repeatedly firing a jammed machine obscures evidence and can damage the copy.

Report source/inspection evidence separately from live results. This library did not fire a cannon in Minecraft.

## Diagnostic map

| Failure | Investigate before increasing power |
|---|---|
| No launch | Missing input edge, busy latch, fuel/feed, unsupported duplication, required inventory or entity absent. |
| Explosion at source | Fuse schedule, obstruction, wrong payload/propellant order, partial simulation or altered chamber. |
| Constant coordinate offset | Wrong schematic origin, facing, magazine offset, controller variant or dimension conversion. |
| Error grows with range | Calibration/motion model mismatch, acceleration counts or loading/release method. |
| Only one direction fails | Sign/channel mapping, asymmetrical calibration, forbidden rotation, target limits. |
| Stops at a boundary | Entity-ticking coverage, loader refresh/bootstrap, owner dependence. |
| Good trajectory, bad combat result | Damage rules, armor/shield/hitbox, arrow source, plugins and impact spacing. |

A ballistic simulator requires a version-specific discrete update model, collision handling and the design's actual impulses. This skill's arithmetic helper deliberately does not invent those inputs or simulate a cannon.
