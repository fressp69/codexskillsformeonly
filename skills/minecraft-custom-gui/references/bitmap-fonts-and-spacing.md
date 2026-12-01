# Bitmap fonts and horizontal spacing

For a vanilla-client custom inventory, a common approach is a bitmap background glyph rendered in the inventory title plus real items in the inventory slots. Use a custom font ID and explicit component font selection instead of overwriting the global default font. Keep codepoints in a shared manifest or registry across the entire pack; private-use assignments below are illustrative only.

Example assets/skillssmp/font/menu.json:
```json
{
  "providers": [
    {
      "type": "bitmap",
      "file": "skillssmp:font/gui/fabricator.png",
      "height": 222,
      "ascent": 13,
      "chars": ["\uE100"]
    },
    {
      "type": "space",
      "advances": {
        "\uE110": -8,
        "\uE111": 8,
        "\uE112": -1,
        "\uE113": 1
      }
    }
  ]
}
```

The image lives at assets/skillssmp/textures/font/gui/fabricator.png. Use a one-cell PNG for one full panel. For a multi-cell atlas, keep rows of chars and columns consistent with the grid. A bitmap's declared height is its rendered logical height; ascent shifts the glyph relative to the baseline and must not exceed height. The values above illustrate a six-row panel, not a universally correct title offset. The client computes bitmap advance using cell ink width and scaling, so do not assume it equals PNG width; transparent trailing pixels, glyph spacing and font metrics matter.

Negative advances move the text cursor left; positive ones move it right. Compose an initial offset, background glyph and compensating advances before any additional title text. If successive panels or icons must overlap, calculate advances for the actual glyphs; a codepoint has one defined advance in the selected font. Use integer logical offsets and a small reusable set of spacing glyphs (e.g. ±1, ±2, ±4, ±8, ±16, ±32, ±64, ±128) if needed. Avoid collisions with other pack fonts. New custom fonts do not automatically inherit ordinary text; append normal labels as components with an appropriate normal font.

Paper/Adventure pattern (imports omitted):
```java
Key menuFont = Key.key("skillssmp", "menu");
Component title = Component.text("\uE110\uE100", NamedTextColor.WHITE).font(menuFont);
Inventory inventory = Bukkit.createInventory(holder, 54, title);
```

This is an illustrative prefix and glyph, not a measured final offset. The user will calibrate actual origin/ascent and client advance. Resource packs alone cannot change server inventory click logic. Avoid unsupported core shader workarounds and avoid requiring OptiFine/Iris unless explicitly part of the project. Fallback to a conventional text title and functional item menu for users without the custom pack, or follow the existing required-pack policy.

References: https://minecraft.wiki/w/Font ; https://jd.papermc.io/paper/1.21.11/org/bukkit/Bukkit.html ; https://docs.papermc.io/adventure/text/
