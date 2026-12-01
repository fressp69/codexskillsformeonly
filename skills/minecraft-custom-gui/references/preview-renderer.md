# Automatic GUI preview (offline)

The Python/Pillow helper renders actual asset layers at explicit logical pixel coordinates and nearest-neighbor enlargement. It is intentionally not a resource-pack validator or Minecraft client emulator. Run it automatically when GUI layout or art is changed, provided the execution environment has Python, Pillow and the input assets. Do not install new dependencies without permission if unavailable.

```sh
python skills/minecraft-custom-gui/scripts/render-gui-preview.py layout.json --out gui-preview.png --scale 3
python skills/minecraft-custom-gui/scripts/render-gui-preview.py layout.json --out gui-slots.png --scale 3 --guides
```

Paths in the manifest are relative to the manifest file, not the script or working directory. Absolute paths are also accepted for local work. Output is a PNG; use a distinct filename for each state and for annotated previews. Never use a preview output as an actual game texture.

Manifest fields:

- rows: 1–6 for classic generic chest layout; omit or set null for a free canvas/HUD.
- canvas: [width,height] in logical pixels; defaults to [176,114+18*rows] for chest mode. Required for free canvas.
- origin: [x,y] for the classic panel within the canvas, default [0,0].
- player_inventory: draw the schematic player inventory and include it in guides (default true). This does not alter the classic geometry or client inventory.
- background: optional RGBA/RGB hex fill; default transparent.
- schematic: true draws a classic-style approximated gray panel and empty slots before real layers; default false. Use true only for early layout or when actual base art is unavailable, and identify it as schematic.
- layers: ordered objects with image (PNG path), x, y and optional size [width,height] (nearest-neighbor resize). Use actual exported panel and decoration assets when available; positions are canvas coordinates.
- slots: ordered objects with slot (raw top slot), optional icon path (scaled to 16×16), optional label (guide only), count (optional preview text), and optional tint-free layer alternatives via separate layers. Coordinates are calculated from rows/origin. Omit icon if unavailable; never invent actual art.
- labels: optional objects with text, x, y, color and optional font path and size. Text uses Pillow fonts, not the Minecraft font engine. Prefer real label PNG layers if exact artwork matters.

Example without supplied textures: [fabricator-layout.json](../examples/fabricator-layout.json). Render it with schematic=true as a layout example, not a finished GUI. For a real panel, set schematic=false and add the approved background image as the first layer, then button and icon assets. Use separate manifests or state-specific asset paths for selected/locked/unlocked previews.

The optional --guides flag overlays top-slot numbers, borders and supplied semantic labels; it does not change the actual artwork. The renderer does not inspect game JSON, validate assets or launch Minecraft. It cannot reproduce vanilla glyph advance, title clipping, screen scale, item model geometry, hover/tooltip rendering or custom shader behavior. User performs all in-game checks.
