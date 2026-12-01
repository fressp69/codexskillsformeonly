# Animation planning and flipbooks

Adapted from blockbench-mcp-project animation and flipbook guidance. Preserve the approved base art and only move the intended effect. Plan timing, start pose, anticipation, progression, peak, fade and seam. For a traveling blade aura, the trailing effect clears behind the front; the blade underneath stays pixel-identical. Avoid unintended shifts in anchor, camera, palette or silhouette. Use separate layers when possible; do not claim flattened art has editable layers.

Each frame is W×H. N frames form a vertical W×(H×N) PNG. Frame 0 is top. Example: eight 32×32 frames produce 32×256, not 32×256 per frame. Use square Java frames by default; explicit animation width/height when supported for rectangular layouts. UVs map to one frame.

Measured crop example, after source art is approved:
```sh
python skills/blockbench-animation-studio/scripts/sheet_to_flipbook.py sheet.png aura.png --grid 4 2 --count 8 --frame-width 32 --frame-height 32 --ticks-per-frame 2 --preview aura-preview.png
```
Use --rects for exact cell rectangles, --indices for explicit ordering, --crop/--gap for measured sheet offsets, default nearest resampling for pixel art, no alpha threshold unless intended. --preview emits APNG. The script does not write runtime metadata.

Example Java metadata alongside aura.png, only when requested:
```json
{"animation":{"frametime":2,"frames":[0,1,2,3,4,5,6,7],"interpolate":false}}
```
At 20 ticks/second this example loops in 0.8s. A native animated texture generally uses the client's shared animation clock; it does not synchronize a one-shot cast. For authoritative per-cast state choose explicit item-model frames or Paper display interpolation, using existing project systems. A Blockbench rig or timeline is not vanilla Java item animation. For supported mod/entity targets use their specific animation codecs.

For 3D preview of a static pose use model architect renderer. Its optional turntable rotates the camera, not the model's animation rig. For animated texture preview use APNG. User performs runtime checks.
