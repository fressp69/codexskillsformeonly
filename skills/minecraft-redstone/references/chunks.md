# Chunk engineering

Read [the historical version notes](java-1.21.11.md) first. In particular, world spawn is not a loader in 1.21.11 and remotely loaded crops are not categorically frozen.

## Coordinates and processing

Chunk X/Z = floor(block coordinate / 16). Local coordinate = block coordinate modulo 16 in the range 0–15. Block X=-1 is chunk -1, local 15; truncation toward zero gives a wrong answer. Chunk columns contain vertical 16-block sections; Y alignment can matter to an individual schematic even though the loading ticket addresses an X/Z column.

| Effective level | Processing class | Machine implication |
|---|---|---|
| <=31 | Entity ticking | Required for normal ongoing TNT, arrow, minecart, item-entity and mob motion. Does not erase proximity/spawning rules. |
| 32 | Block ticking | Redstone, scheduled block processing and block entities can operate; do not rely on moving entities. |
| 33 | Border | Loaded/accessibility boundary, not a normal ticking machine area. |
| Weaker/outside full processing | May have partial data/load states | Do not equate a chunk's existence on disk or a loaded-chunk API result with simulation. |

Evidence: [Java chunk loading](https://minecraft.wiki/w/Chunk), corroborated by [server-level tick documentation](https://minecraftdocs.dev/systems/server/server-level-tick). Current reference pages can cover newer releases; preserve the version boundary and check exact ticket constants against target source when making a boundary-critical plan.

Ticket strength propagates outward with increasing level; multiple sources overlap and the strongest effective ticket wins. For an isolated source level L at (cx,cz), a useful square-footprint model is `L + max(abs(dx),abs(dz))`. This describes ticket propagation, not terrain-generation time or every external plugin's scheduler.

## Ticket sources and loader architecture

- **Players:** server simulation distance controls simulation; client render distance controls what is shown. Seeing the cannon from a distant camera does not keep its payload processing. Server view distance and modded distant terrain are separate again.
- **Portal traffic:** a transported entity supplies a destination-side level-30 ticket, normally for 300 GT. The isolated footprint is 3×3 entity ticking, 5×5 block ticking and 7×7 including border. An idle lit portal alone is not a continuous ticket. Build a return/supply loop with refresh headroom; verify portal linking, transit rules and that the return side also remains operational. [Portal](https://minecraft.wiki/w/Nether_portal), [chunk-loader tutorial](https://minecraft.wiki/w/Tutorial:Chunk_loader)
- **Thrown pearls:** owned flying pearls can supply loading while the owner is online, including across dimensions. Logout, death rules, collision and restart are operational dependencies. The [inspected 1.21.11 code](vanilla-code-study.md#chunk-constants-resolved-for-the-target-version) establishes a level-31 source, 40 GT ticket lifetime and normal 39 GT refresh timer. An isolated source gives one entity-ticking chunk, 3×3 inclusive block-ticking and 5×5 inclusive border footprints. **Do not infer 3×3 entity ticking from the old phrase “loads a 3×3 area.”** Other tickets can strengthen coverage. [Pearl](https://minecraft.wiki/w/Ender_pearl), [historical wording](https://minecraft.wiki/w/Java_Edition_1.21.2).
- **Administrative forcing:** `/forceload` is useful in an authorized test setup but is not a survival mechanism. It uses block X/Z arguments, not chunk indices. Record dimension and remove only test tickets added by the test. Do not silently add permanent forceloads to a user's world.

## Plan the whole footprint

For a requested complete survival loader, obtain a concrete layout rather than ending with “use portal traffic.” [BasicRedstone's Java 1.21.11 tutorial](https://www.youtube.com/watch?v=tTU6HKZykeg) is an exact-version creator lead with a schematic link in its description; it was located by indexed metadata, not inspected here. A useful deliverable must include both portal assemblies, linking coordinates, entity capture/return method, refresh controller, starting supplies, on/off control and recovery. Choose an owner-independent portal design when owner logout is required. Do not assume an older minecart/item loader survives later portal-motion changes solely from its title.

List every component's coordinates and required processing class. Include staging, payload alignment, flight, reception and recovery, not merely the button and controller. Track positions during each movement phase. The machine must not depend on its next action to load the chunk required for that action to occur.

For a flying machine, fixed loading at the dock does not cover the journey. For a cannon, do not assume a TNT/arrow projectile creates its own loading tickets. Portal and pearl loading have specific mechanisms; ordinary projectiles do not inherit them. Do not insist every long-range design continuously loads the entire path either: inspect the actual design's staged loading, suspension and release method.

## Recovery and diagnosis

If a machine stops at a repeated world coordinate, overlay chunk boundaries before changing delays. If redstone continues while entities stall, compare processing classes. If a loader works until logout, isolate owner dependence. If restart breaks it, inspect bootstrap supplies and dimension activity.

Ask the user to test idle, moving and busy states across departure/return, owner logout/login, normal restart and an interrupted refresh loop. Record actual state and recovery; a generic promise of “unload-proof” is insufficient. Resume a precision machine through its documented reset rather than blindly re-firing into half-processed entities.
