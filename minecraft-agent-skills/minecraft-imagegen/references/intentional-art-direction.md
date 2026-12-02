# Intentional Minecraft art direction: avoiding "AI slop"

## User-approved case study — Unstable SSMP server icon (2026-12-02)

Brief: a Minecraft Java server-list icon for Unstable SSMP (Unstable Simulated Survival Multiplayer), inspired by the Unstable SMP experience. The first concept was followed by the user's instruction "avoid making it look like ai slop pls!" The second concept received "PERFECT!" This is observed aesthetic feedback, not proof that a 64×64 production export was tested.

| First concept | Approved second concept | Reusable lesson |
|---|---|---|
| Cracked dark obsidian-like cube with giant metallic S | Familiar grass/dirt block split by a red fault | Use a recognizable Minecraft object transformed by the actual theme; do not default to letter emblems. |
| Intense red/orange bloom, beams and particle effects | Small hard-edged red accents along the split | Spend accent colors on meaning, not spectacle. |
| Nether-like background silhouettes and multiple effects | Near-black quiet background and generous negative space | Give the silhouette breathing room; remove secondary scenery. |
| Busy texture, shiny emblem, dramatic lighting | Limited-looking green, brown, violet-gray and red ramps; broad pixel clusters | Specify deliberate texels, restrained shading and coherent material groups. |
| Ring, emblem, cube and lighting compete | One fractured block, subordinate broken simulation ring and sparse glitch bars | One subject, one narrative transformation, one supporting motif. |

Design rationale: the grass block communicates Minecraft survival immediately; the discontinuity communicates instability; the broken geometric boundary suggests a simulation. These are interpretations of visible design choices, not hidden reasoning or universal rules. The second icon has a centered isometric composition with a readable silhouette and purposeful asymmetry. It still has minor softness/texture variation at source resolution; "pixel-art-looking" does not establish a true 64×64 grid.

## Default response to requests to avoid generic AI-looking art

Translate the request into positive, concrete constraints before generation. Optimize for the actual use case and final display size, not maximum detail. For Minecraft icons and sprites:

1. Identify the one visual idea that expresses the server, item or feature. Prefer a thematic Minecraft-native object or original emblem over arbitrary initials, generic esports crests or unrelated scenery.
2. Establish a bold silhouette and composition with intentional negative space, a restrained palette of material ramps, and one meaningful accent. Use hard pixel clusters, simple directional shading, and deliberate geometry.
3. Avoid unsolicited text, metallic extruded letters, gratuitous glow/bloom, lens flares, cinematic haze, excessive particles, noisy checker textures, hyperreal reflections, ornamental borders and multiple competing focal points. Do not ban these universally: use them only if specifically requested or necessary to the design.
4. Use a small number of purposeful details. Preserve style continuity across the asset family. Do not copy the approved grass block/ring motif into unrelated projects; transfer the principle, not the motif.
5. When revising, preserve user-approved elements and alter only what the feedback requires. Treat explicit user approval as authoritative for style, not automatic runtime validation.

## Server-list icon production

Java server icon target: exactly 64×64 PNG, filename `server-icon.png`, placed in the server root. The large generated image is a concept/source, not the deployable icon. After approval, use the exact approved source; contain it proportionally in the square without accidental cropping; use nearest-neighbor for intentional pixel art. Inspect at native 64×64 and in a 512×512 nearest-neighbor enlargement of the finished icon. If the pixel grid, silhouette or small details fail at native scale, disclose the issue and revise with user approval rather than silently repainting. Verify dimensions and PNG readability, preserve intended alpha/background, and distinguish preview from game file. Do not claim a server-list test without one.

## Example art brief

"Square Minecraft Java server-list icon designed for 64×64 readability. One recognizable isometric grass/dirt block split by a jagged red simulation fault; a simple interrupted gray-violet geometric boundary and a few sparse glitch pixels, subordinate to the block. Near-black quiet background, clear margin, limited material ramps, flat directional pixel shading, clean hard stepped edges, coherent pixel clusters. No text, lettermark, cinematic bloom, lens flare, smoke, excessive particles, photorealistic detail or unrelated scene. Deliberate visual hierarchy; the subject must read at thumbnail size."

Adapt the object, color and motif to each new brief. Use the existing ImageGen concept/review/native conversion workflow; do not use an image render as a substitute for editable geometry, atlas or functional assets.
