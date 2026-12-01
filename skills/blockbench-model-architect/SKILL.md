---
name: blockbench-model-architect
description: "Create or revise editable Blockbench .bbmodel geometry, cuboids, pivots, per-face UVs and display transforms; produce actual offline textured orthographic and isometric previews for Java block/item models, without live Blockbench."
---

# Blockbench Model Architect

Use for Minecraft 3D items, tools, mechanical props, decoration, and Blockbench asset work. Inspect the actual source and existing approved design before edits. Default for SkillsSMP: Paper 1.21.11, Java 21, vanilla Java client. Choose the exact model format before creating geometry. For purely server-side animated Display entities use [paper-display-fx](../../paper-display-fx/SKILL.md) instead; a .bbmodel is not a Paper entity rig.

## Workflow

Read [practical asset design lessons](references/asset-design-lessons.md) for user feedback and geometry reduction. For armor use [Armor Architect](../minecraft-armor-architect/SKILL.md).

Read [hybrid geometry and source-model interpretation](references/hybrid-geometry.md) for angular/planar models and modular assets. For exported pack JSON use [resource-pack study](../minecraft-resource-pack-study/SKILL.md) and its offline adapter.

1. Read [geometry and format decisions](references/geometry-and-formats.md). Establish silhouette, axes, proportions, intended orientation, real runtime target, joint/pivot positions and a practical element budget. Prefer texture detail for features that do not change silhouette or motion.
2. Create editable, named cuboids and stable UUIDs with real face UVs and texture references. Preserve existing groups, IDs, geometry, display slots and user edits unless requested. For new Java items start from the project's own working .bbmodel schema if available; otherwise use the example generator as an illustrative starting point, not a guarantee of client compatibility.
3. Apply [texture architect](../blockbench-texture-architect/SKILL.md) for texel density and atlas planning; [animation studio](../blockbench-animation-studio/SKILL.md) for frame motion; [resource pack](../../minecraft-agent-skills/minecraft-resource-pack/SKILL.md) for actual game export. For finished weapon art obey [weapon art](../minecraft-weapon-art-and-combat/SKILL.md) delivery conventions.
4. Automatically render supported geometry with [offline preview](references/offline-preview.md) when making or revising a 3D model. Produce front/side/top/isometric views and optional turntable/UV atlas preview. These must derive from actual model data; do not substitute generated concept art for the model.
5. Deliver self-contained .bbmodel (embedded PNG data, no absolute texture dependencies) plus preview when requested, or describe where preview was generated. Keep game export separate unless authorized. User opens the model in Blockbench and performs all in-game checks.

No live MCP connection, arbitrary mesh/rig support, game client, paid API or automated model acceptance validator is assumed. If the offline renderer encounters unsupported features, explain the limitation rather than claiming exact rendering.
