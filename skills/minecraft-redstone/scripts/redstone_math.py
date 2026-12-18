#!/usr/bin/env python3
"""Offline Java redstone arithmetic. No world access or physics simulation."""
import argparse
import json
from decimal import Decimal, InvalidOperation, ROUND_FLOOR


def finite_decimal(value):
    try:
        result = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("Expected a finite number") from exc
    if not result.is_finite():
        raise ValueError("Expected a finite number")
    return result


def coordinate(value):
    block = int(finite_decimal(value).to_integral_value(rounding=ROUND_FLOOR))
    return {"block": block, "chunk_or_section": block // 16, "local": block % 16}


def timing(value, unit="gt", tps="20"):
    value, rate = finite_decimal(value), finite_decimal(tps)
    gt = value * (2 if unit == "rt" else 1)
    if unit not in ("gt", "rt"):
        raise ValueError("Unit must be gt or rt")
    if value < 0 or rate <= 0 or gt != gt.to_integral_value():
        raise ValueError("Use nonnegative whole GT (half RT allowed) and positive TPS")
    return {"game_ticks": int(gt), "redstone_ticks": str(gt / 2),
            "seconds_at_assumed_constant_tps": str(gt / rate), "assumed_tps": str(rate)}


def ticket(level, cx=0, cz=0, at=None):
    if not 0 <= level <= 33:
        raise ValueError("Ticket level must be between 0 and 33")
    regions = {}
    previous = 0
    for name, threshold in (("entity_ticking", 31), ("block_ticking", 32), ("border", 33)):
        radius = threshold - level
        area = (2 * radius + 1) ** 2 if radius >= 0 else 0
        regions[name] = {"outer_radius_chunks": radius if radius >= 0 else None,
                         "inclusive_area_chunks": area, "exclusive_ring_chunks": area - previous}
        previous = area
    result = {"source_chunk": [cx, cz], "source_level": level, "regions": regions,
              "model": "isolated Chebyshev ticket propagation; excludes other tickets and server modifications"}
    if at is not None:
        effective = level + max(abs(at[0] - cx), abs(at[1] - cz))
        kind = ("entity_ticking" if effective <= 31 else "block_ticking" if effective == 32
                else "border" if effective == 33 else "outside_modeled_full_processing")
        result["queried_chunk"] = {"coordinates": list(at), "effective_level": effective, "class": kind}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    chunks = commands.add_parser("chunk", help="Floor player/block coordinates, including negatives")
    chunks.add_argument("x")
    chunks.add_argument("z")
    chunks.add_argument("--y", help="Also calculate vertical section and local Y")
    clock = commands.add_parser("time", help="Convert GT/RT to nominal wall time; not a timing simulator")
    clock.add_argument("value")
    clock.add_argument("--unit", choices=("gt", "rt"), default="gt")
    clock.add_argument("--tps", default="20")
    load = commands.add_parser("ticket", help="Isolated source footprint, not a live chunk query")
    load.add_argument("level", type=int)
    load.add_argument("--cx", type=int, default=0)
    load.add_argument("--cz", type=int, default=0)
    load.add_argument("--at", type=int, nargs=2, metavar=("CHUNK_X", "CHUNK_Z"))
    args = parser.parse_args()
    try:
        if args.command == "chunk":
            result = {"x": coordinate(args.x), "z": coordinate(args.z)}
            if args.y is not None:
                result["y"] = coordinate(args.y)
        elif args.command == "time":
            result = timing(args.value, args.unit, args.tps)
        else:
            result = ticket(args.level, args.cx, args.cz, args.at)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
