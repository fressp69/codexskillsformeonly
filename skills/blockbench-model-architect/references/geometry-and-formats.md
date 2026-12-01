# Geometry, hierarchy and format decisions

Adapted conceptually from blockbench-mcp-project's modeling, blockbench-use and format references (see ../../blockbench-source/ATTRIBUTION.md).

## Plan and build

- Start with three orthographic silhouettes, a recognizable main body, functional subassemblies and material palette. Budget repeated parts before multiplying them. Use the fewest cuboids needed to express silhouette, recesses and depth. Surface scratches, seams and tiny fasteners usually belong in texture art.
- Minecraft Java models use X/Y/Z model units; 16 units represent a nominal block. Confirm front orientation against the existing model; Java display rotations are not the same as element rotations. Separate local element origin/pivot, group organization, and item display slot transforms. Preserve original axes and hand alignment during revisions.
- Use meaningful part names and persistent UUIDs. Keep groups organized by function and joint. A Java block/item group is editor organization, not an animated runtime bone. For an articulated runtime model, choose a supported rig format or use Paper Display entities and compose rest transforms through parents.
- Avoid overlapping coplanar surfaces; deliberate intersections are fine when they do not produce z-fighting or block intended motion. Do not remove faces that a required view or pose reveals.
- Use actual per-face UV rectangles, independent textures where supported, and preserve explicit mirror/rotation settings. See texture architect for density.

## Choose target

| Target | Approach |
|---|---|
| Java block/item | Cuboids, version-specific element rotation/bounds, face UVs, item display slots. Export resource-pack JSON separately when asked. For 1.21.11 don't assume arbitrary mesh or skeletal animation support. |
| Bedrock entity / compatible mod rig | Actual bones, pivots, target-specific geometry and animation codecs; outside offline Java preview support. |
| Generic mesh | Mesh topology and real format exporter; don't pretend a mesh is a vanilla Java item. |
| Paper display animation | Use existing paper-display-fx, real local transforms and server state. |

Do not convert Java/Bedrock/generic formats merely by renaming a file. Inspect the actual .bbmodel version and target runtime support. Sources: https://blockbench.net/wiki/docs/bbmodel/ and https://blockbench.net/wiki/blockbench/formats/ .

## Self-contained delivery

Use the approved source project as template when possible. Embed PNG data in textures[].source; maintain texture UUID/id and per-face indices. Project UV resolution is not necessarily physical bitmap resolution. Preserve the original model's metadata, display settings, animation data and texture paths where appropriate; for a standalone handoff avoid machine-specific absolute paths. The example generator illustrates a Java cuboid project only. A generated .bbmodel is an editor project, not by itself a runtime model definition.
