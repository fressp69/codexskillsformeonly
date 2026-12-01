# Armor and FurfSky reference study — 2026-12-01

Source: user-supplied my-minimal-armor-1.21.11-v1.4.zip, Glowing 3D Armor.zip, Just 3d armors 1.4.zip, FurfSky Reborn.cats.zip (v2.0-pre.3). These are observations from the local catalogue and representative source inspection; no third-party art, source models or shader code is included. FurfSky is all-rights-reserved; retain techniques, not assets. Counts exclude operating-system metadata; CATS rows count inner files. No client testing.

| Pack | Files | PNG | Item/block models | Explicit models | Elements | Item definitions | JEM | GEO | Animation metadata |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimal | 125 | 124 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Glowing | 395 | 184 | 56 | 11 | 215 | 26 | 78 | 0 | 0 |
| Just 3D | 367 | 169 | 72 | 72 | 1510 | 42 | 72 | 0 | 0 |
| FurfSky | 17069 | 4874 | 4156 | 88 | 270 | 5556 | 0 | 78 | 257 |

Minimal: standard armor textures with transparent regions and trim palettes; diamond humanoid/leggings visible coverage roughly 7.5%/2%. 124 PNGs, 75 unique decoded pixel images.
Glowing: custom entity models and 12 shader files across four version-specific overlays. 72 PNGs contain alpha 252. Preserve near-opaque alpha exactly when shaders interpret it. 184 PNGs, 120 unique.
Just 3D: 169 unique PNGs; 4 shader files. Alpha 253 occurs in 100 PNGs, 252 in 84 (overlap possible). Diamond held models have 20/34/7/12 elements for helmet/chest/legs/boots; enchanted variants 34/68/14/24. Observed player JEM boxes 8/14/12/8 respectively, with sizeAdd and nested transforms. Separate held-item models from worn geometry. CEM requires compatible client.
FurfSky: 2997 PNGs are 16×16, 720 are 32×32, 337 are 64×32, 164 are 176×221, 150 are 64×64. 3736 unique decoded pixel images. In a sample of 377 static 16×16 melee/ranged/magic/tool sprites, median visible colors 13 and median painted coverage 34.4%. These describe a sample, not rules. 210 of 257 animation definitions use default 2-tick timing; stored frames may not equal playback frames. Examples: Hyperion 16×448 (28 frames), Aspect of the Void 16×624 (39). Hyperion composite includes base, backlight emission 3 and emissive elements at 15; feature support depends on target. All 78 GEO definitions are head-bound, 218 cuboids in total, not full-body rigs. Legacy Divan helmet has two inflated head cubes; the newer helmet_model variant has four total cubes (two inflated head layers plus two rotated zero-depth planes). See [exact source paths](source-atlas/model-and-config-references.md). GUI has 141 definitions, 179 modifiers, four themes and 164 full-size 176×221 backgrounds; modular connectors and progression states; 121 configurable overlays. Slot repositioning and custom predicates need Catharsis. Use reusable graphical components while preserving real vanilla slot positions.

CATS v1 public format: https://catharsis.meowdd.ing/miscellaneous/cats_file_format . Pack metadata and dependencies: https://catharsis.meowdd.ing/pack_metadata/ . Reading an archive does not reproduce its runtime. Use local read-only inspection; never execute bundled Lua or shaders as code. Counts measure files, not independent designs. For future implementation see Armor Architect, pixel-art discipline, shader-alpha guidance, modular GUI themes, and asset design lessons.
