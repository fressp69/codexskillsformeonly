# Inventory coordinates and GUI art

## Chest-style geometry (logical pixels)

For the classic Java generic 9-column chest screen, start with a 176 px wide panel and height 114 + 18 × rows (rows 1–6). Top slot item origins typically x=8+18×column, y=18+18×row, relative to the panel. Item icons occupy 16×16 logical px; slot pitch is 18. Raw top slot = row×9+column. Player storage begins at x=8, y=31+18×rows, hotbar at y=89+18×rows. These are classic layout starting coordinates, not universal screen or font-title coordinates. Other container types have different geometry. Custom overlays may extend outside the container visually, but cannot move vanilla hitboxes.

For six rows, the classic panel is 176×222, top inventory slots 0–53. Row/column indexing is zero-based. The player inventory has three rows and a hotbar; do not confuse its slot indices with raw top slots. Preserve the source screen and exact target version. Use manifest origin offsets for larger artwork.

## Art and design

- Design at logical pixel size; use integer-multiple resolution for higher-detail textures, with a deliberate logical display size. Do not stretch pixel art to fit. A 352×444 texture may represent a 176×222 panel at 2× source resolution.
- Set the slot map first, then compose frames, separators and decorative panels. Make available, selected, locked, disabled, and affordable/unaffordable states distinct by icon, contrast and label.
- Keep item stacks as foreground icons. A title glyph overlay is drawn as text and can cover the background, but does not create new click targets. Avoid drawing over item count, durability, labels and cursor.
- Use actual PNG transparency. Keep title font tint white if original colors should survive. Existing pack styles and namespaces take priority.
- Use a separate font namespace and allocate codepoints in a shared registry. Do not replace assets/minecraft textures globally unless the user intends to restyle every matching vanilla screen.
- Vanilla GUI sprites replace or support known client UI assets; adding a new sprite alone does not cause the client to display it. Real arbitrary widgets and free-positioned click targets require a compatible client mod or supported native screen feature.

For item PNGs refer to the existing imagegen skill; for custom item model selection use the resource-pack conditional assets reference. Keep native PNGs, optional layered sources, and enlarged previews distinct.
