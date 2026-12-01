---
name: blockbench-animation-studio
description: "Plan Minecraft animated textures, preserve immutable base art, assemble flipbook strips from measured sprite grids, generate APNG previews and distinguish texture motion from editor rigs and Paper runtime animation."
---

# Blockbench Animation Studio

Read [selective pixel motion](references/selective-pixel-motion.md) for immutable base art and layered effects.

Read [state models and effects](references/state-models-and-effects.md) when selecting between animated textures and pre-generated pose models.

Use for animated item/block textures, moving energy overlays, atlas flipbooks and animation planning. Read [texture architect](../blockbench-texture-architect/SKILL.md) and [model architect](../blockbench-model-architect/SKILL.md) where relevant. Existing weapon art and paper-display-fx skills take precedence for specialized runtime motion.

1. Establish native frame dimensions, count, tick timing, loop/one-shot behaviour and exact immutable regions. Keep motion separate from base geometry/art. Read [animation and flipbook workflow](references/animation-and-flipbooks.md).
2. For generated art follow native imagegen workflow if available. For existing frames use measured crops and actual source indices, not guessed grid or visual order.
3. Run the bundled upstream sheet_to_flipbook.py (Python/Pillow) with --preview to generate vertical strip and automatic APNG. Do not use an animation preview as game texture. Author matching version-specific .png.mcmeta when actual resource-pack integration is requested.
4. For model-based motion choose supported target: vanilla Java animated texture, item-model state selection, or server Paper Display transforms; skeletal animation requires compatible mod/entity format. Do not promise vanilla Java playback of Blockbench bone animation.
5. Deliver source frames/strip/preview as requested; for finished weapon .bbmodel art preserve the existing self-contained delivery preference. User handles in-game validation. No external API or live MCP.

