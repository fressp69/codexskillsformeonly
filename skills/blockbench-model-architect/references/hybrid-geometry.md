# Hybrid geometry and source-model interpretation

Read when an angular silhouette, thin panel, complex VFX or multipart prop needs more than axis-aligned cubes.

- Use real cuboids for visible thickness, edges, supports and silhouettes that must survive multiple viewpoints. Use rotated cuboids where target version permits; explicitly record local origin. For thin trim or stylized angular visual effects, use an alpha-cutout rectangular plane with original triangle/polygon artwork in its UV region. Transparent pixels do not create collision or true solid geometry.
- A single rectangular plane can suggest a triangle from the intended view, but disappears edge-on. For two-sided visibility provide correct opposite faces and mirror UVs where appropriate. For apparent volume combine several angled planes or a solid body; avoid coplanar overlaps and unintended back-face artifacts. Never advertise alpha-cutout planes as true mesh triangles.
- Choose palette and texel density after geometry; use a low-resolution atlas if the silhouette remains readable. Avoid making every tiny detail a cuboid. Conversely, if a detail changes silhouette at normal view, geometry is often better than texture.
- In exported Java JSON, face UVs use a logical 16×16 coordinate space; Blockbench projects may use a different logical grid. Use target version's supported rotations; distinguish legacy axis/angle from newer x/y/z objects. Euler composition and rescale can differ from an offline preview.
- Plan modular subassemblies with stable origins, common axis and rest pose; exported item models are static, not runtime bones. For actual motion use existing Paper display controllers or supported client format.
- Use the [pack study renderer](../../minecraft-resource-pack-study/SKILL.md) to inspect representative exported models, not screenshots inferred from names. Source-derived previews are illustrative; user opens actual assets in game.
