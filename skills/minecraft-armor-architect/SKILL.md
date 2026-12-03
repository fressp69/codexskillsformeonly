---
name: minecraft-armor-architect
description: "Design Minecraft-style armor, wearable texture layers, layered cuboid shells, helmets and articulated player-relative equipment; interpret JEM/GEO source armor and render editable Blockbench cuboid concepts offline."
---

# Minecraft Armor Architect

Use for helmets, chestplates, leggings, boots, full suits, and equipment artwork. Read the root AGENTS.md, existing user edits and target version. Default SkillsSMP is Paper 1.21.11 with unmodified Java clients. Decide whether deliverable is inventory artwork, held item, editable full-body concept, vanilla equipment texture layers, or client-dependent custom worn geometry BEFORE modeling.

- [FiskHeroes suit design lessons](references/fiskheroes-design-lessons.md): layered armor, sparse light masks, state-driven nanite coverage, folding modules, propulsion effects and legacy-to-modern rendering boundaries.
- [Player proportions](references/player-proportions.md): standard player and limb pivots, coordinate conventions.
- [Layered geometry](references/layered-armor-geometry.md): thin plates, inflation, silhouette and movement.
- [Equipment textures](references/armor-layer-texturing.md): conventional humanoid/leggings UV layout and alpha.
- [Cross-face continuity](references/cross-face-continuity.md): adjacent edges and proportional UVs.
- [JEM/GEO interpretation](references/jem-and-geo-models.md): distinguish formats, bindings and transforms.
- [Rendering contexts](references/equipment-rendering.md) and [vanilla vs modded](references/vanilla-vs-modded.md): choose compatible implementation.

Workflow: establish player rest pose, palette and logical pixel density together; draw the main shell and face artwork; add only silhouette-changing plates; map each face proportionally and paint neighboring edges in their correct orientation; use named limb groups with stable pivots and self-contained embedded PNGs. Preserve latest user-approved edits. Prefer texture details over unnecessary blocks. Read the [practical design lessons](../blockbench-model-architect/references/asset-design-lessons.md) and [reference pack findings](../minecraft-resource-pack-study/references/armor-and-furfsky-findings.md).

Render actual supported static cuboid geometry automatically with scripts/render-armor-preview.py when Python/Pillow are available. For equipment layer textures use the optional --layer1/--layer2 inputs to illustrate the standard player mapping. Deliver editable .bbmodel and preview when requested, distinguish solid mannequin concepts from wearable shells and actual runtime assets. Do not promise a generic .bbmodel can equip itself on a vanilla client. No automated acceptance validation or Minecraft execution; user checks final fit and visuals.
