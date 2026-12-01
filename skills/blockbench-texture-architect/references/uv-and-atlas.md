# UV scale, distortion and atlas design

Based on the UV scale and distortion reference from blockbench-mcp-project; see ../../blockbench-source/ATTRIBUTION.md.

For a rectangular face with physical surface edge lengths Lu,Lv, logical UV grid Uw,Uh, actual single-frame bitmap Fw,Fh, and rectangle [u1,v1,u2,v2]:

- sampled pixels along U = abs(u2-u1) × Fw/Uw; along V = abs(v2-v1) × Fh/Uh.
- densities = sampled pixels / corresponding surface edge length.
- for target density d, choose logical spans d × Lu × Uw/Fw and d × Lv × Uh/Fh.

Match axes after UV quarter-turns. North/south faces have X/Y spans; east/west Z/Y; up/down X/Z. Rigid rotation does not change face lengths. A 32×4-unit surface at 4 px/unit needs 128×16 image pixels; a square patch would stretch grain. Compare both density and material feature scale. Don't divide by zero on collapsed faces; preserve deliberate flat-color mapping.

Atlas planning: assign proportional rectangular islands, reserve only needed padding, reuse mirrored regions intentionally, preserve seam orientation, and use repeated painted strips rather than assuming atlas subregions wrap. Unique painted labels need separate islands. A different physical bitmap size does not necessarily change logical UVs. For animated textures use single-frame dimensions, not the total strip height.

Choose native pixel-art scale deliberately (16/32/64 for typical item art; atlas may differ). Keep nearest-neighbor resampling, no unintended smoothing; maintain transparent padding and pixel grid. Use a checker concept or atlas preview when useful; final acceptance is user-owned.
