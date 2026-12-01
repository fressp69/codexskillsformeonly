# Minecraft implementation analysis

## Locate the runtime path

- Bukkit family: start at `plugin.yml` or `paper-plugin.yml`, follow the declared main class, lifecycle hooks, registration calls, listeners, commands and services.
- Fabric: read `fabric.mod.json`, entrypoints, mixins and access wideners. Trace registration from initializer classes.
- NeoForge/Forge: read mod metadata and event-bus entry points, then follow registries and subscribers.
- Shared libraries: inspect dependency metadata and shaded packages; distinguish bundled dependencies from this plugin's own code.

## Trace features end to end

For an ability, item, boss, projectile, command or mechanic, follow registration → trigger → validation/cooldown → state changes → scheduled updates → collision/damage/effects → completion/cancellation → cleanup. Search for the actual class and method names; do not assume names from a prompt or another plugin. Check both normal and early-exit paths for cleanup and duplicate execution.

Record the server/API versions, mapping namespace when known, dependency versions, class-file major versions, and decompiler limitations. Obfuscation, remapping, reflection and generated code can make names unreliable. Use bytecode as corroboration when reconstructed control flow looks suspicious.

## Evidence report

For each conclusion, label it **Verified**, **Inferred**, or **Unknown**. Give a source path and method or bytecode location. Explain relevant branches, timing, units, coordinate system, assumptions, edge cases and performance costs. Separate observed implementation from recommendations for a new implementation; do not reproduce proprietary implementation code wholesale.
