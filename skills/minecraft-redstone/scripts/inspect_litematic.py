#!/usr/bin/env python3
"""Extract exact offline placement records from a downloaded .litematic.

Requires nbtlib (PyPI). Does not launch Minecraft, paste, rotate, or repair a build.
Entity ownership identifiers and arbitrary block-entity NBT are not exported.
"""
import argparse
import collections
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path

MAX_BYTES = 32 * 1024 * 1024
MAX_VOLUME = 2_000_000


def unpack_index(words, index, bits):
    """Litematica's continuous long packing, including crossing a word boundary."""
    start = index * bits
    word, shift = divmod(start, 64)
    value = (int(words[word]) & ((1 << 64) - 1)) >> shift
    if shift + bits > 64:
        value |= (int(words[word + 1]) & ((1 << 64) - 1)) << (64 - shift)
    return value & ((1 << bits) - 1)


def region_min(position, size):
    return [p + min(0, s + 1) for p, s in zip(position, size)]


def inspect(path):
    try:
        import nbtlib
    except ImportError as exc:
        raise ValueError("Install nbtlib into your chosen Python environment first") from exc
    raw = path.read_bytes()
    if len(raw) > MAX_BYTES:
        raise ValueError("Input exceeds 32 MiB limit")
    if raw[:2] == b"\x1f\x8b":
        with gzip.GzipFile(fileobj=io.BytesIO(raw)) as stream:
            decoded = stream.read(MAX_BYTES + 1)
    else:
        decoded = raw
    if len(decoded) > MAX_BYTES:
        raise ValueError("Expanded input exceeds 32 MiB limit")
    nbt = nbtlib.File.parse(io.BytesIO(decoded))
    version = int(nbt.get("Version", 0))
    if version not in (5, 6, 7):
        raise ValueError(f"Unsupported Litematica version {version}; inspect its format first")
    blocks, entities, inventories, regions = {}, [], [], []
    volume_total = 0
    for name, region in nbt["Regions"].items():
        position = [int(region["Position"][k]) for k in "xyz"]
        size = [int(region["Size"][k]) for k in "xyz"]
        dims = list(map(abs, size))
        if any(d == 0 for d in dims):
            raise ValueError("Zero-sized region")
        volume = dims[0] * dims[1] * dims[2]
        volume_total += volume
        if volume_total > MAX_VOLUME:
            raise ValueError("Combined region volume exceeds two million blocks")
        minimum = region_min(position, size)
        palette = [p.unpack() for p in region["BlockStatePalette"]]
        if not palette:
            raise ValueError("Empty block palette")
        bits = max(2, (len(palette) - 1).bit_length())
        words = region["BlockStates"]
        if len(words) != (volume * bits + 63) // 64:
            raise ValueError("Packed block-state length does not match region volume")
        nonair = 0
        for y in range(dims[1]):
            for z in range(dims[2]):
                for x in range(dims[0]):
                    index = (y * dims[2] + z) * dims[0] + x
                    slot = unpack_index(words, index, bits)
                    if slot >= len(palette):
                        raise ValueError("Block-state index is outside its palette")
                    state = palette[slot]
                    if state["Name"] in ("minecraft:air", "minecraft:cave_air", "minecraft:void_air"):
                        continue
                    nonair += 1
                    pos = tuple(a + b for a, b in zip(minimum, (x, y, z)))
                    block = {"pos": list(pos), "id": state["Name"],
                             "properties": state.get("Properties", {})}
                    if pos in blocks and blocks[pos] != block:
                        raise ValueError(f"Conflicting non-air region overlap at {pos}")
                    blocks[pos] = block
        regions.append({"name": str(name), "pivot": position, "signed_size": size,
                        "minimum": minimum, "nonair_records": nonair})
        for entity in region.get("Entities", []):
            # Entity Pos is relative to the region pivot, unlike block-array indices.
            entities.append({"id": str(entity["id"]),
                             "pos": [round(float(v) + p, 6) for v, p in zip(entity["Pos"], position)],
                             "owned": "Owner" in entity, "sitting": bool(entity.get("Sitting", False))})
        for tile in region.get("TileEntities", []):
            pos = [int(tile[k]) + m for k, m in zip("xyz", minimum)]
            for item in tile.get("Items", []):
                item = item.unpack()
                inventories.append({"pos": pos, "block_entity": str(tile.get("id", "")),
                                    "slot": int(item.get("Slot", -1)), "id": item.get("id", ""),
                                    "count": int(item.get("count", item.get("Count", 0))),
                                    "potion": item.get("components", {}).get("minecraft:potion_contents", {}).get("potion", "")})
    records = sorted(blocks.values(), key=lambda b: (b["pos"][1], b["pos"][2], b["pos"][0]))
    return {"filename": path.name, "sha256": hashlib.sha256(raw).hexdigest(),
            "format_version": version, "minecraft_data_version": int(nbt.get("MinecraftDataVersion", 0)),
            "metadata_total_blocks": int(nbt.get("Metadata", {}).get("TotalBlocks", 0)),
            "regions": regions, "nonair_unique_blocks": len(records),
            "snapshot_block_counts": dict(sorted(collections.Counter(b["id"] for b in records).items())),
            "blocks": records, "entities": entities, "inventories": inventories,
            "note": "Static snapshot, not a survival bill of materials or an in-game test. Dynamic states and owner-bound entities need commissioning."}


def write_report(report, output):
    output.mkdir(parents=True, exist_ok=True)
    (output / "inspection.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    with (output / "placements.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("x", "y", "z", "block_id", "properties_json"))
        for block in report["blocks"]:
            writer.writerow((*block["pos"], block["id"], json.dumps(block["properties"], sort_keys=True)))
    with (output / "layers.md").open("w", encoding="utf-8") as stream:
        stream.write("# Exact block-state snapshot\n\n+X east, +Y up, +Z south. Coordinates are relative to the schematic origin. Dynamic states are observations, not placement commands.\n")
        last_y = None
        for block in report["blocks"]:
            if block["pos"][1] != last_y:
                last_y = block["pos"][1]
                stream.write(f"\n## Y={last_y}\n\n| X | Z | Block | Properties |\n|---:|---:|---|---|\n")
            x, _, z = block["pos"]
            props = ", ".join(f"{k}={v}" for k, v in sorted(block["properties"].items())) or "—"
            stream.write(f"| {x} | {z} | {block['id']} | {props} |\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schematic", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="Folder for new offline inspection files")
    args = parser.parse_args()
    try:
        if args.out.exists() and any(args.out.iterdir()):
            raise ValueError("Output folder is not empty; choose a new inspection folder")
        report = inspect(args.schematic)
        write_report(report, args.out)
    except (ValueError, OSError, KeyError, IndexError, RecursionError) as exc:
        parser.error(str(exc))
    print(f"Data version {report['minecraft_data_version']}; {report['nonair_unique_blocks']} non-air blocks; SHA256 {report['sha256']}")
    print(f"Wrote exact placement/layer records to {args.out.resolve()}")


if __name__ == "__main__":
    main()
