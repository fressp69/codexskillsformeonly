# Advanced HUD bars, font positioning and themed tooltips

## Binary-width bars
Instead of one texture per filled width, create power-of-two strips at a common logical height, for example 1,2,4,8,16,32,64,128 pixels. For integer value v clamped to 0..128, compose the strips corresponding to set bits in v (87 = 64+16+4+2+1). A background/empty bar can remain fixed; fill is composed on top using offset glyphs. All strips must share matching edge colors and internal pattern phase; use separate caps or an end treatment rather than repeating a beveled cap at every segment. Use original PNGs, not reference pack art.

Glyph advance is not simply image width: bitmap glyph ink, scaling and inter-glyph spacing affect positioning. Use the actual font metrics and compensating negative space advances; the same font can include paired ±1..256 space glyphs. Ensure no accidental gaps, bold or tint effects. Use a registry, separate namespace and appropriate Adventure component font. Create variants with identical bitmap glyphs but different ascent for different rows; negative ascent can offset below baseline. Actual placement depends on client surface and GUI scale, so user calibrates in-game. Offline render a bar by composing native segment PNGs at the desired x/y positions with the GUI preview renderer. The preview does not emulate Minecraft glyph metrics.

## Nine-slice tooltip art
The source packs use gui.scaling nine_slice metadata on paired background/frame PNGs; the scaling width/height is logical sprite size, not necessarily source pixel size. Keep corners fixed, edges extend and center stretches or tiles according to the target's supported metadata. Plan generous readable inner space and a legible border; theme rarity/classes with color and icon motifs. Example original configuration:
```json
{"gui":{"scaling":{"type":"nine_slice","width":48,"height":48,"border":6,"stretch_inner":true}}}
```
Use assets/<ns>/textures/gui/sprites/tooltip/<style>_background.png and <style>_frame.png with corresponding .png.mcmeta where supported. Select via target version's tooltip_style item component; confirm API and component syntax against actual project. Do not promise arbitrary layout, buttons or runtime behavior from tooltip images. Keep user-owned verification.

## Additional UI patterns
Use separate selected/normal panel assets and model-state icons for progress and locked states. Invisible/empty item render states still require server click policy; do not create a real clickable area just by drawing a button. Keep ordinary text legible, avoid global font replacement unless intended. [Source study](../../minecraft-resource-pack-study/references/four-pack-findings.md).
