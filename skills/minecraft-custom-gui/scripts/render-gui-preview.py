#!/usr/bin/env python3
"""Offline GUI layout compositing; no Minecraft or resource-pack validation."""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

NEAREST = Image.Resampling.NEAREST


def render(config, directory, guides=False):
    rows = config.get("rows")
    if rows is not None and (not isinstance(rows, int) or not 1 <= rows <= 6):
        raise ValueError("rows must be 1..6, or null for free canvas")
    canvas = config.get("canvas")
    if canvas is None:
        if rows is None:
            raise ValueError("free canvas requires canvas: [width,height]")
        canvas = [176, 114 + 18 * rows]
    ox, oy = config.get("origin", [0, 0])
    image = Image.new("RGBA", tuple(canvas), config.get("background", "#00000000"))
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default()

    def asset(path, size=None):
        with Image.open(directory / path) as src:
            png = src.convert("RGBA")
        if size is not None:
            png = png.resize(tuple(size), NEAREST)
        return png

    def slot_xy(index):
        return ox + 8 + 18 * (index % 9), oy + 18 + 18 * (index // 9)

    def player_coords():
        if rows is None or not config.get("player_inventory", True):
            return []
        return [(ox + 8 + 18 * c, oy + 31 + 18 * rows + 18 * r)
                for r in range(3) for c in range(9)] + [
                (ox + 8 + 18 * c, oy + 89 + 18 * rows) for c in range(9)]

    def empty_slot(x, y):
        draw.rectangle((x-1, y-1, x+16, y+16), fill="#8b8b8b")
        draw.line((x-1, y-1, x+16, y-1), fill="#373737")
        draw.line((x-1, y-1, x-1, y+16), fill="#373737")
        draw.line((x-1, y+16, x+16, y+16), fill="#ffffff")
        draw.line((x+16, y-1, x+16, y+16), fill="#ffffff")

    if rows is not None and config.get("schematic", False):
        draw.rounded_rectangle((ox, oy, ox+175, oy+113+18*rows), radius=4,
                               fill="#c6c6c6", outline="#303030")
        for i in range(rows * 9):
            empty_slot(*slot_xy(i))
        for xy in player_coords():
            empty_slot(*xy)

    for layer in config.get("layers", []):
        image.alpha_composite(asset(layer["image"], layer.get("size")),
                              (layer["x"], layer["y"]))

    for label in config.get("labels", []):
        label_font = (ImageFont.truetype(str(directory / label["font"]), label.get("size", 10))
                      if label.get("font") else font)
        draw.text((label["x"], label["y"]), label["text"],
                  fill=label.get("color", "#ffffff"), font=label_font)

    slots = config.get("slots", [])
    if slots and rows is None:
        raise ValueError("slots require a chest layout; use layers for free canvas")
    named = {}
    for entry in slots:
        i = entry["slot"]
        if not isinstance(i, int) or not 0 <= i < rows * 9:
            raise ValueError(f"cannot render top slot {i} for {rows} rows")
        x, y = slot_xy(i)
        if entry.get("icon"):
            image.alpha_composite(asset(entry["icon"], (16, 16)), (x, y))
        if entry.get("count") is not None:
            draw.text((x+16, y+16), str(entry["count"]), fill="white",
                      font=font, anchor="rs", stroke_width=1, stroke_fill="black")
        if entry.get("label"):
            named[i] = entry["label"]

    if guides and rows is not None:
        for i in range(rows*9):
            x, y = slot_xy(i)
            color = "#00e5ff" if i in named else "#ffdf70"
            draw.rectangle((x-1, y-1, x+16, y+16), outline=color)
            draw.text((x, y), str(i), font=font, fill=color,
                      stroke_width=1, stroke_fill="#000000")
        for x, y in player_coords():
            draw.rectangle((x-1, y-1, x+16, y+16), outline="#999999")
        # Keep semantic labels in a separate legend so no long text overlaps slots.
        if named:
            legend_width = max(image.width, 20 + max(int(draw.textlength(f"{i}: {label}", font=font))
                                                    for i, label in named.items()))
            expanded = Image.new("RGBA", (legend_width, image.height+16+14*len(named)), "#252a32")
            expanded.alpha_composite(image, (0, 0))
            legend = ImageDraw.Draw(expanded)
            legend.text((6, image.height+2), "TOP SLOT ACTIONS", font=font, fill="#ffffff")
            for n, (i, label) in enumerate(sorted(named.items())):
                legend.text((6, image.height+15+14*n), f"{i}: {label}", font=font, fill="#00e5ff")
            image = expanded
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("layout", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--scale", type=int, default=3)
    parser.add_argument("--guides", action="store_true")
    args = parser.parse_args()
    if args.scale < 1:
        parser.error("--scale must be a positive integer")
    config = json.loads(args.layout.read_text(encoding="utf-8"))
    result = render(config, args.layout.resolve().parent, args.guides)
    if args.scale != 1:
        result = result.resize((result.width*args.scale, result.height*args.scale), NEAREST)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    result.save(args.out, format="PNG")
    print(f"Preview (not a game screenshot): {args.out} ({result.width}x{result.height})")


if __name__ == "__main__":
    main()
