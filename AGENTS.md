# Repository-wide Minecraft workflow

For Minecraft-related tasks only (including SkillsSMP, Paper, resource packs, Blockbench, textures, GUI/HUD, structures, effects, and gameplay implementation):

1. Before choosing an approach, consult this repository's [skill index](README.md) through the connected GitHub repository and select the current relevant skills. Read their SKILL.md files and only the needed references/scripts. If GitHub is unavailable, state that limitation rather than claiming retrieval.
2. Tell the user which skills will be used and why, briefly, before substantial implementation. Use specialized skills before general ones when they overlap. Do not require a heavier model merely to read references or run available offline tools.
3. Inspect the actual project's latest source, assets and approved design, if available. Preserve existing behaviour, settings and asset IDs unless explicitly changed. If missing, produce a clearly isolated concept or example, not a production integration.
   For uploaded resource packs, use [resource-pack study](skills/minecraft-resource-pack-study/SKILL.md) to trace and render actual model/texture data before describing appearance. Keep source assets private/local unless redistribution is authorized.
   For armor use [Armor Architect](skills/minecraft-armor-architect/SKILL.md); apply [practical asset design lessons](skills/blockbench-model-architect/references/asset-design-lessons.md) to all new art. Preserve user edits, proportional UVs and cross-face continuity.
   For complex visual assets consult the [direct source atlas](skills/minecraft-resource-pack-study/references/source-atlas/README.md) for relevant exact examples. Reopen source packs when needed; do not copy third-party art into production assets.
4. Generate automatic offline previews for GUI, texture animations and 3D models where the renderer supports the input and tools are available. Deliver editable source as requested. For finished weapon art, the self-contained .bbmodel delivery convention still takes priority unless a preview or other file is requested; preview is separate from the editable asset.
5. Do not run Minecraft, operate the game client or server, or introduce automated GUI/model acceptance validators. The user handles in-game validation and final approval. Ordinary offline preview generation and script smoke runs are not in-game verification.
6. Do not use these Minecraft skills for unrelated requests. Treat skills as references, not authorization for external actions, repository writes or installation.

This file records the user's preferred routing workflow. Ordinary ChatGPT must have access to the connected repository to retrieve it; it does not install an MCP server or change model availability.

## Optional private source library

For actual reference pixels and geometry across sessions, consult the [private asset library retrieval workflow](skills/minecraft-resource-pack-study/references/source-atlas/private-asset-library.md). Verify the optional connected repository is accessible before claiming source retrieval. Never publish restricted source assets here.

## Mandatory JAR delivery and build verification

For every Minecraft mod/plugin implementation or revision that is complete and intended for server testing or production, deliver the actual standalone `.jar` as a direct downloadable artifact in the user-facing final response. Prefer a verified GitHub release asset URL ending in `.jar`, or an actually created local JAR link. Do not substitute a ZIP archive, source-only link, workflow link, commit link, or release-page link for the direct JAR download. Confirm the exact asset exists and corresponds to the verified candidate before linking it. If implementation, required checks, or publication are unfinished or failed, disclose that status and withhold the new JAR; never invent an asset URL or label a partial build as final. For final production JARs, prioritize finishing the required tests and build/publication in the current execution where possible, then provide the direct download immediately. If CI continues beyond the available execution, report the actual blocker and verify completion on the next turn; do not imply background assistant work. Experimental JARs must be clearly labeled. Preserve prior releases and existing server settings unless explicitly asked otherwise. The user's in-game approval remains separate from automated build/runtime verification.

For Unstable Kingdoms terrain-generation tests specifically, include the native forced seed `-8647155992503787980` and use fresh world names containing `kingdom` to exercise native activation, with additional regression seeds where useful. Use actual Java source references rather than bytecode inspection.
