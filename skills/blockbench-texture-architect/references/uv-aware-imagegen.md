# UV-aware image generation

Extract face and region coordinates from actual model:
```sh
python skills/blockbench-texture-architect/scripts/extract-uv-layout.py item.bbmodel --out uv-layout.json
```

Use the output as a flat atlas brief, not as an image of the 3D object. Specify logical and physical canvas, top-left origin, each region's exact pixel bounds, expected material and face, hard-edged texels, consistent scale, transparent unused areas, and no shadows/text beyond approved art. A high-resolution generation should represent an integer enlargement of the actual atlas where possible. Reserve unique regions for asymmetric labels and motifs; identical UVs share the same art. Keep mirrored coordinates and quarter-turns distinct.

Use native ImageGen only when available and the user requests generation; follow minecraft-imagegen approval rules. Never send credentials to external services. Generated imagery may cross boundaries: use deterministic crops or pixel painting where necessary, and do not claim automatic precise atlas registration.

After approval, use bundled resizer:
```sh
python skills/blockbench-texture-architect/scripts/resize_to_atlas.py generated.png atlas.png --width 64 --height 64
```
Optional --crop X Y W H; nearest/center is default; only use alpha threshold or alternate sampling if authorized because it changes approved pixels. Preserve the source separately. Re-render actual model.
