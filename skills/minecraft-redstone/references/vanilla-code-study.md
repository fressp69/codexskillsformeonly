# Offline Java 1.21.11 implementation study

Inspected 2026-12-18 using the user's previously supplied official server JAR. The target was **never executed**. Only original factual analysis is included here; Minecraft class files, decompiled Java, mappings and creator assets are not redistributed in this skill.

## Provenance and limits

- Bundler SHA-1: `64bb6d763bed0a9f1d632ec347938594144943ed`, matched against Mojang's version metadata.
- Bundler SHA-256: `f83b8e093865806f931c7e34aae41b177d4c076335263dd124c75d6d65dd1726`.
- Inner archive entry: `META-INF/versions/1.21.11/server-1.21.11.jar`.
- Inner archive SHA-256: `ec47239a8de246335e1d54f6ac319bd35641778eb4b6a6da06372840d02fcebc`.
- Official [version manifest](https://piston-meta.mojang.com/mc/game/version_manifest_v2.json); [1.21.11 server mappings](https://piston-data.mojang.com/v1/objects/5621e9253f05fd57872bbe7f8ddf5f9a7d525955/server.txt), SHA-1 verified as `5621e9253f05fd57872bbe7f8ddf5f9a7d525955`.
- Safe archive extraction and selected-class CFR 0.152 decompilation were performed offline. Mapped names were resolved from official mappings. CFR reported unresolved dependencies and imperfect reconstruction in some methods; these are selected readable branch/data observations, not a compilable deobfuscated server or runtime test.

## Findings and mapped locations

| Location in official mapped source | Inspected implementation | Supported conclusion |
|---|---|---|
| `data/minecraft/recipe/wind_charge.json` | One breeze rod ingredient, four wind-charge result | Capturing projectile entities is distinct from crafting ammunition items. |
| `data/minecraft/loot_table/entities/breeze.json` | Rod pool gated by `killed_by_player`, Looting count function | A purely environmental breeze grinder is not automatically a rod farm. |
| `data/minecraft/loot_table/blocks/stone.json` | Stone branch requires Silk Touch; alternative is cobblestone with explosion-survival condition | TNT does not convert the generator into a stone-item/Silk Touch farm. Drop survival still needs the actual explosion context/rules. |
| `WebBlock.entityInside` (`ekf`) | Calls `makeStuckInBlock` with a nonzero vector; has a living-entity effect variant | Web contact establishes movement state; it does not alone prove permanent projectile stasis. |
| `Entity.move` (`cgk`, mapped source 785–896) | Active `stuckSpeedMultiplier` branch clears the multiplier and delta movement; movement scaling excludes the piston mover type | A piston-triggered move can consume the web state and zero velocity. |
| `PistonMovingBlockEntity.moveEntityByPiston` (`eob`, 199–207) | Uses `Entity.move` with `MoverType.PISTON`, then block-effect processing | Connects the relevant moving-piston collision path to the movement-state mechanism. |
| `AbstractHurtingProjectile.tick` (`dem`, 68–103) | Computes projectile trajectory/position and applies block effects; includes owner-removal/unavailable-chunk removal conditions | Ordinary projectile flight differs from a walking entity's move path; source lifetime and loading matter to stored charges. |
| `AbstractWindCharge` (`det`) | Zero acceleration, ordinary air inertia of 1, wind-charge collision exceptions and burst/removal paths | Do not model a stopped charge as an ordinary dropped item or a gravity-driven arrow. This does not certify a complete catcher. |
| `BreezeWindCharge.explode` (`deu`) versus `WindCharge.explode` (`dev`) | Different burst parameters/calculators | The breeze and player/dispenser variants are not interchangeable calibrated propellants. |
| `WindCharge.noDeflectTicks`, `deflect` (`dev`) | Initial value 5, countdown and refusal branch while positive | Fresh player-type charges have an initial deflection restriction; do not apply its timing automatically to breeze charges. |
| `FishingHook.shouldStopFishing` (`ddz`, 284–295) | Owner alive, rod in either hand, squared distance <=1024; otherwise discard | A normally ticking distant bobber does not have unlimited range. |
| `FishingHook.tick` and `retrieve` (`ddz`) | Both invoke the stop check | Remote designs depend on processing state, not merely hiding the fishing line visually. |
| `Wolf.hurtServer` (`cxu`, 438–444) | After an initial protection check, clears ordered-to-sit before super damage handling | Qualifying damage can release sitting state; exact armor/damage cases still need testing. |
| `FollowOwnerGoal` (`col`) | Eligibility and periodic movement/teleport branches | Standing is one stage, not guaranteed arrival. |
| `TamableAnimal.shouldTryTeleportToOwner`, `teleportToAroundBlockPos`, `canTeleportTo` (`cii`, 234–276) | Squared-distance threshold 144; up to 10 candidate attempts, offsets X/Z -3..3 with inner positions excluded, Y -1..1; suitability/collision checks | Do not promise teleportation into an exact block or rely on a stale universal 5×1×5 destination diagram. |

The failed-owner/unavailable-chunk condition in the projectile superclass is evidence of a removal path, not a full specification of every ownership-resolution or unload lifecycle case. Record actual tests before promising indefinite charge persistence.

## Chunk constants resolved for the target version

Inspected `TicketType` (`axm`), `ServerPlayer` (`axg`), `ThrownEnderpearl` (`dfc`), `ServerChunkCache` (`axc`), `TicketStorage` (`dxl`), `ChunkLevel` (`awh`) and `FullChunkStatus` (`awt`).

- `TicketType.ENDER_PEARL` has timeout **40 GT**; `PORTAL` has **300 GT**.
- `ServerPlayer.placeEnderPearlTicket` passes radius argument **2** through `ServerChunkCache.addTicketWithRadius` into `TicketStorage`.
- That storage operation calculates full-status level minus radius. The inspected level mapping uses FULL=33, BLOCK_TICKING=32 and ENTITY_TICKING=31, so the pearl source ticket is **31**.
- `registerAndUpdateEnderPearlTicket` returns the timeout minus one; the pearl tick path renews on its timer or a chunk change. Thus the normal refresh timer is **39 GT**, distinct from the ticket lifetime.

Together with normal outward ticket propagation, an isolated pearl has one entity-ticking center chunk, a 3×3 inclusive block-ticking footprint and a 5×5 inclusive border footprint. This resolves the ambiguity in older “loads 3×3” wording. Other tickets can strengthen those chunks; owner/logout/death and world startup remain separate lifecycle questions.

These constants support the wolf-remote analysis and correct sizing of farm/charge storage. They do not prove that a complete remote mechanism or cannon survived restart. No game, server or world generation was run as part of this study.
