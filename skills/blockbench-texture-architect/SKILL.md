---
name: blockbench-texture-architect
description: "Design UV-aware Blockbench textures and atlases, preserve texel density and approved pixel art, extract real per-face UV coordinates from Java .bbmodel files, and resize atlas artwork offline."
---

# Blockbench Texture Architect

Read [pixel-art discipline](references/pixel-art-discipline.md), [shader-sensitive alpha](references/shader-alpha-preservation.md) and [cross-face continuity](../minecraft-armor-architect/references/cross-face-continuity.md) for native art production.

For palette, selective highlights, emissive-mask art and sizing shared/multiple atlases, read [material art and atlas budget](references/material-art-and-atlas-budget.md).

Use with [model architect](../blockbench-model-architect/SKILL.md) for geometry and [imagegen](../../minecraft-agent-skills/minecraft-imagegen/SKILL.md) for generation. Inspect actual .bbmodel, texture frames, logical UV sizes and face assignments before changing art. Preserve approved art, alpha, geometry and UVs unless requested.

1. Extract actual face layout with scripts/extract-uv-layout.py; use [UV scale and atlas design](references/uv-and-atlas.md). Choose texel density based on geometry and target, not just texture dimensions.
2. For new art use [UV-aware prompting](references/uv-aware-imagegen.md). Give image generation the exact regions and intended colors; don't assume output hits precise boundaries. If native ImageGen is unavailable, report it and use existing art or deterministic drawing only as appropriate; no external paid API.
3. Convert the approved artwork with scripts/resize_to_atlas.py, preserving exact aspect, texel alignment and alpha. Do not use a square item-sprite preview rule for a rectangular atlas or animation strip. Keep native artwork and preview separate.
4. Embed native PNG in the model as requested, keep texture references and logical UV sizes correct, and use the offline model renderer for actual geometry previews. User handles final visual/runtime validation.

For authentic vanilla materials use the Java edition asset from the actual target pack or client assets available to the user; do not blindly assume Bedrock naming or tinting. See [vanilla textures](references/vanilla-textures.md).
