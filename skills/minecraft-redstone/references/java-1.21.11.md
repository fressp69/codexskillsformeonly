# Java 1.21.11 boundaries

Research baseline: 2026-12-18. Stable vanilla Java 1.21.11; not Bedrock 1.21.111 and not Java snapshots or 26.x. Sources may be maintained beyond this target. Preserve historical release notes when current documentation differs.

## Changes that invalidate older advice

- 1.21.9 removed fixed spawn chunks and `spawnChunkRadius`. World-spawn placement alone no longer keeps a machine ticking; supply a loader or an administrative ticket.
- Dimensions stay active with players, forceloads, portal activity, or flying pearls. A remote design needs both suitable local processing and a continuing activity source.
- Startup loads include forceloads and portal activity; thrown pearls are listed for singleplayer startup. Do not infer dedicated-server, owner-offline pearl startup from singleplayer behavior.

Evidence: [Mojang 1.21.9, World Loading and Spawn Chunks](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-9). The release also added shelves and comparator-readable copper golem statues, relevant newer inputs rather than required replacements for older controls.

[Mojang 1.21.5](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-5) expanded random ticking to blocks in simulation distance or loaded through other sources, including pearls. Remotely loaded crops can grow when their other conditions hold. Mob spawning and lightning retain player-related restrictions; a loader is not a universal player substitute. This change does not promise random ticks in every merely loaded border chunk.

[Mojang 1.21.11](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-11) moved gamerules into a registry with namespaced snake_case identifiers. Use `minecraft:random_tick_speed`, not `randomTickSpeed`. The fire rule is now `minecraft:fire_spread_radius_around_player`: 0 disables spread and -1 permits it without nearby players. Do not reuse the removed `doFireTick`/`allowFireTicksAwayFromPlayer` rules. `/stopwatch` measures real time independently of game ticks; `/tick` measures/controls game progression. Use this distinction to diagnose wall-time delays, not as proof of circuit order.

## Platform fingerprint

Record server version/build, vanilla/Fabric/NeoForge/Paper, gameplay-changing mods/plugins, relevant experiments, simulation distance, chunk tickets, gamerules, and optimization settings. Client shaders/Sodium are not proof of server-side physics changes. Fabric alone does not establish altered vanilla mechanics; installed mods matter.

[Paper's bug-fix documentation](https://docs.papermc.io/paper/misc/paper-bug-fixes/) documents deliberate differences including piston duplication. Configuration can restore selected behaviors; this is not a complete vanilla-compatibility switch. Consult the **target build's** configuration documentation before proposing a change. Enabling an exploit or changing rules belongs to requested server work, not merely explaining a build. Failure on Paper is not by itself evidence of incorrect block placement.

## Evidence labels

- **Release-supported:** historical official notes establish a version-line rule.
- **Mechanics reference:** maintained Java documentation; historical edge cases may need checking.
- **Source-inspected:** pinned controller/artifact actually read; not proof its machine runs on 1.21.11.
- **Creator-reported:** preserve scope/date of the author's compatibility claim or warning.
- **Proposed:** original plan/adaptation requiring in-game tests.
- **User-verified:** record environment, artifact hash, results and coverage before assigning this label.

No Minecraft runtime was launched while authoring this library. Controller source and [selected official 1.21.11 classes/data](vanilla-code-study.md) were inspected offline; creator videos were located through indexed descriptions/metadata, not watched frame by frame. No creator world or schematic is bundled. Advanced design studies are not certified 1.21.11 builds. See the additional [farm/wind evidence ledger](farm-wind-sources.md).
