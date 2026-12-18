# Small coordinate fixtures

Original teaching layouts, logically reviewed but **not run in Minecraft**. Coordinates are relative to a chosen origin. +X=east, +Z=south, +Y=up. All unspecified space is air. Place nonconductive decorative blocks only where the layout permits; these examples use stone supports deliberately. No commands or world edits were executed during authoring.

## Repeater delay line

Materials: 1 lever, 1 repeater, 1 redstone lamp, 3 stone. Place:

| Coordinate | Block/state |
|---|---|
| (0,0,0), (1,0,0), (2,0,0) | Stone |
| (0,1,0) | Floor lever, initially off |
| (1,1,0) | Repeater facing east, delay=4 |
| (2,1,0) | Redstone lamp |

The lever directly supplies the repeater's rear. Turning it on should light the lamp after the 8 GT repeater delay; lamp turn-off has its own behavior, so do not use the lamp's falling edge to infer repeater latency. Retrigger only after observing the prior state. [Repeater](https://minecraft.wiki/w/Repeater)

## Torch inverter

Materials: 2 stone, 1 lever, 1 redstone wall torch. Place stone at (0,0,0) and (0,1,0), a floor lever at (0,2,0), and a wall torch at (1,1,0) attached to the east face of the upper stone (`facing=east`).

Off lever → lit torch. On lever → powered attachment block → unlit torch after its response delay. Inspect the torch directly; no output wiring is implied. This teaches attachment-block power and inversion without adding a clock. [Torch](https://minecraft.wiki/w/Redstone_Torch)

## Copper-bulb stored toggle

Materials: 3 stone, 1 lever, 1 copper bulb, 1 comparator, 1 lamp. Place stone at (0,0,0), (2,0,0), (3,0,0); bulb at (1,1,0), floor lever at (0,1,0), comparator at (2,1,0) facing east in compare mode, lamp at (3,1,0). The bulb floats without a support requirement; adding stone below it is optional and changes the material count by one.

Initialize bulb unlit and lever off. Lever on toggles the bulb on and comparator reads 15; lever off retains lit state. Next on edge toggles it off. Keep side inputs to the comparator clear. This stores a toggle, not a complete interlocked door controller. [Bulb](https://minecraft.wiki/w/Copper_Bulb)

## Comparator subtract fixture

Materials: 7 stone, 2 levers, 1 comparator, 1 repeater, 1 lamp. Place stone floor at all (x,0,z) for x=0..2, z=-1..0, plus stone at (1,0,-2). Place main lever (0,1,0), comparator (1,1,0) facing east in subtract mode, lamp (2,1,0), side lever (1,1,-2), and repeater (1,1,-1) facing south with delay=1.

Main lever supplies A=15 or 0; side lever through repeater supplies B=15 or 0. Main on/side off → lamp on. Both on → zero output. Main off → zero regardless of side. Wait for the side repeater to settle before reading truth-table states. This is an analog subtraction demonstration, not a claim of instantaneous Boolean logic. [Comparator](https://minecraft.wiki/w/Comparator)

## From fixture to full mechanism

For doors, use the [piston sequence](piston-mechanisms.md) to separate motion from controller implementation. For a flying engine or cannon, obtain a real schematic; these fixtures intentionally do not invent a small substitute for a precision machine.
