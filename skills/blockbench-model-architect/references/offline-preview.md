# Offline Java cuboid preview

Python 3.10+ and Pillow. No Minecraft, Blockbench, GPU, MCP or network required. Run from any directory:

```sh
python skills/blockbench-model-architect/scripts/render-bbmodel.py item.bbmodel --out previews/item --size 480 --turntable 16
```

Outputs front.png (from +Z/south), side.png (from +X/east), top.png (from +Y), iso.png, atlas.png when textures exist, and optionally turntable.gif. The rasterizer uses orthographic projection, per-pixel depth and nearest-neighbor sampling. It reads embedded or local relative PNG textures, per-face UVs, face quarter-turns, element origins/rotations, and the logical project/texture UV resolution. Alpha cutout is approximate; fractional transparency is not composited in depth order. Animated textures use the first frame when frame dimensions are declared or the Java square-strip heuristic applies.

Supported subset: Java block/item cuboids with explicit per-face UVs. Meshes, box-UV-only elements, rotated bone groups, rescale corrections, item display-slot camera transforms, custom shaders, animation rigs, client lighting and actual Minecraft rendering are outside its scope. For unsupported elements/settings the script reports limitations or refuses the unsupported format; it does not certify the model. Untextured/disabled faces are skipped; missing referenced textures are reported and shown with a diagnostic color. Texture orientation is a preview convention, not proof of exact exporter equivalence. Never overwrite actual model or textures.

For an actual authored test object:
```sh
python skills/blockbench-model-architect/scripts/make-demo-model.py demo.bbmodel
python skills/blockbench-model-architect/scripts/render-bbmodel.py demo.bbmodel --out previews/demo --turntable 12
```
The user performs final Blockbench and in-game verification. No acceptance validator is included.
