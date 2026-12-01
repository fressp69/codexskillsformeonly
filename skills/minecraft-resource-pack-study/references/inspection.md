# Repeatable pack inspection

## Catalogue and evidence

Run:
```sh
python skills/minecraft-resource-pack-study/scripts/catalogue-pack.py pack.zip --out catalogue.json
```
The catalogue is a read-only inventory, not a validator. It records model JSON paths, explicit geometry counts, rotations, planar elements, texture counts/dimensions, metadata, item model references and font/GUI-related assets. Counts include actual ZIP file members (not directory entries), not unique artwork; multiple states may reuse the same model. Parse failures are reported as limits, not silently counted as valid. A pack's advertised format range does not prove compatibility.

For an item of interest locate assets/<namespace>/items/<id>.json and list concrete model references in branches. A selector may dispatch by display context, component, predicate or numeric state; follow the relevant branch. Use the actual model file and its parent chain. Resolve #texture aliases recursively, including inherited bindings; direct namespaced texture locations omit .png. Missing vanilla assets require a local dependency or explicit reporting, not a guess. Java face UV coordinates are normalized to a logical 16×16 grid in exported model JSON even for a 64×64 PNG. Do not treat them as physical texel coordinates or re-scale blindly.

```sh
python skills/minecraft-resource-pack-study/scripts/render-pack-model.py pack.zip example:item/demo --out preview/demo --size 420
```

The model argument is the concrete model ID, not an item selector. The helper follows locally available parents, supports explicit face UVs, legacy axis/angle and newer x/y/z rotation objects (Euler approximation), texture aliases, first animation frame and multiple textures. It uses the existing renderer; the result is diagnostic illustration only. Missing parents/textures, implicit UVs, fractional alpha, rotation rescale, special shaders, generated sprites without explicit cuboids, exact display-context transforms and client lighting are limitations. Do not infer functionality from missing geometry.

## Describe appearance from the evidence

Look at actual renders/texture crops, not merely dimensions or names. Describe silhouette and object type, major components, dominant palette, accent placement, surface shading and identifiable motifs. Rotate the view if shape is ambiguous. Record element count and texture dimensions separately. If a preview cannot be produced, say so and limit claims to measured source facts. Compare actual artwork without reproducing it in public repositories.

## Transfer to new designs

Identify which visual idea survives at inventory scale and which is only apparent at close view. Prefer original shapes, colors and motifs; derive techniques, not pixel-for-pixel copies. Keep source provenance and state whether a feature requires vanilla version support, a client mod, shader or server logic. No gameplay or model acceptance testing is performed by this workflow.
