# Material art, pixel density and atlas budget

Use the actual silhouette and visible face areas to choose texture resolution. For simple item icons/materials, 16×16 can be enough; 32×32 is a practical starting point for compact custom objects; 64×64 often fits more unique faces. 128–512 atlases may be appropriate for many mapped parts, equipment or overlays without increasing texel density. These are starting points, not mandatory caps. Estimate native face area at target pixels/unit, pack islands, allow padding, then choose the smallest fitting atlas. Multiple atlases are useful for separate material families or animation; unnecessary unique textures increase complexity.

Use coherent ramps: deepest recess, main material, deliberate highlight. Group pixels into recognizable clusters rather than random noise; choose contrasts that still read at inventory scale. Paint seams and repeated fasteners instead of adding tiny geometry unless silhouette requires it. Use near-black for depth rather than indiscriminate outlines; local highlight positions should explain the volume. Preserve transparent areas and original art across revisions.

Separate alpha cutout, translucent art and emissive masks. Bright colors can look luminous without actual emissive rendering. For supported client mods, author separate masks with only intended luminous pixels. OptiFine-style _e masks/CTM require compatible features; no promise of vanilla glow or connected textures. For vanilla world effects use existing supported light/display strategies and distinguish visual effect from emitted world light.

Read the [source observations](../../minecraft-resource-pack-study/references/four-pack-findings.md) when choosing an inspiration technique; do not reuse original pack pixels without permission.
