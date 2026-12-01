---
name: minecraft-custom-gui
description: "Design and implement Minecraft Java resource-pack inventory menus, GUI art, bitmap-font overlays, negative-space glyphs, custom menu icons, HUDs and Paper menu interaction; render offline pixel-perfect layout previews from real assets. Prefer this skill for SkillsSMP Fabricator, skill trees, class selection, upgrades and custom GUI work."
---

# Minecraft Custom GUI

## Start here

Read this skill when any requested deliverable involves a Minecraft GUI, inventory menu, custom HUD, icon layout, bitmap-font overlay or GUI artwork. Use it together with existing skills, not instead of them. Fetch the actual project source and resource pack first; preserve namespace, item IDs, private-use glyph assignments, inventory size, approved art, layout and existing functionality unless asked to change them.

Default for SkillsSMP: Paper 1.21.11, Java 21, unmodified Java Edition clients with the server resource pack. Respect the actual project target over this default. Do not assume client mods, shader hacks or third-party plugins are installed.

## Route by need

- Reusable themes and progression graphics: [modular progression and themes](references/modular-progression-and-themes.md).

- Advanced bars, offset fonts, nine-slice tooltips: [advanced bars and tooltips](references/advanced-bars-and-tooltips.md).

- Visual design, slot mapping and preview: this skill, [methodology](methodology.md), [layout and art](references/layout-and-art.md).
- Font overlays and positioning: [bitmap fonts and spacing](references/bitmap-fonts-and-spacing.md) and [resource-pack skill](../../minecraft-agent-skills/minecraft-resource-pack/SKILL.md).
- Native pixel art, concept work and approved texture conversion: [imagegen skill](../../minecraft-agent-skills/minecraft-imagegen/SKILL.md); use its square 512 preview rule for item sprites, not rectangular panels. If image generation is unavailable, deterministic compositing of available assets is still possible; do not pretend generated art exists.
- Menu behaviour: [Paper integration](references/paper-integration.md) plus [plugin development skill](../../minecraft-agent-skills/minecraft-plugin-dev/SKILL.md).
- HUDs: [HUD patterns](references/hud.md); distinguish native interfaces from mod-dependent designs.
- For weapon-specific art and editable Blockbench delivery, use the [weapon art skill](../minecraft-weapon-art-and-combat/SKILL.md); this GUI skill does not replace it.

## Execution

1. Inspect actual assets, current menu code, dependencies and intended user interaction. Determine whether the task is an artwork-only mockup, resource-pack implementation or complete functional GUI.
2. Choose the actual vanilla container type and slot map before drawing. Use a per-menu bitmap title glyph and space advances when appropriate; do not globally replace vanilla chest textures for a single menu. Native item models supply real clickable icons; artwork is decorative.
3. Plan a consistent native-pixel panel, text, icon system and interaction states. Reuse approved assets and existing palette. Keep separate editable artwork layers where practical.
4. Produce a preview automatically whenever creating or revising GUI layout or art and local Python/Pillow and assets are available. Use the bundled [renderer](scripts/render-gui-preview.py) and [preview guide](references/preview-renderer.md). Provide the clean preview and, when useful, an annotated slot-map preview. Render from the same layout and actual PNGs used in the deliverable. If assets are missing, label placeholders or report the limitation.
5. When implementation is requested, wire server-side actions and pack identifiers to the same slot map. Only change requested files and preserve unrelated behaviour. Do not implement artwork-only concepts without authorization.
6. Deliver source assets, layout manifest, generated preview and changed integration files as appropriate. Distinguish native game assets from previews. State any approximations or dependency assumptions.

## Boundaries

- Offline preview generation only; no automated GUI validation scripts, in-game testing, live server operation or simulated client interaction. The user performs runtime verification and accepts alignment and behaviour.
- A preview is a deterministic composited layout illustration, not a client screenshot or proof of Minecraft rendering. Do not claim runtime accuracy.
- Keep these instructions short; load linked references on demand rather than repeatedly copying the entire bundle into context.
- Examples: [Fabricator](examples/fabricator.md), [skill selection and upgrades](examples/skill-selection.md), [HUD](references/hud.md).
