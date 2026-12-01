# Four resource-pack reference studies (December 2026)

Source: user-supplied Kings-Weapons-Pack.zip, NewGlowingOres-§6[Border]§r.zip, AltarSMP-ResourcePack.zip, serum SMP.zip. Observations rechecked against archive members and JSON on 2026-12-01. No original assets or code copied. Pack authorship/license is not established for Kings, Altar and Serum; Glowing Ores includes CC BY-NC-SA 4.0. Keep source files and renders local unless authorized. Counts are archive members, not deduplicated art.

| Pack | Files | Model JSON | PNG | Animation metadata | Models with elements | Total elements |
|---|---:|---:|---:|---:|---:|---:|
| Kings | 356 | 82 | 96 | 0 | 6 | 164 |
| Glowing Ores | 449 | 0 | 411 | 0 | 0 | 0 |
| Altar | 1981 | 631 | 611 | 40 | 608 | 4042 |
| Serum | 2067 | 782 | 736 | 12 | 761 | 17543 |
| Total | 4853 | 1495 | 1854 | 52 | 1375 | 21749 |

Note: models with an elements key are counted here, including any empty list; do not equate this with nonempty geometry. Counts can differ from a renderer's supported subset.

## Kings Weapons: efficient silhouette, UI and HUD
- Lifestealer: assets/kings/items/lifestealer.json directly selects kings:item/lifestealer; model has 52 elements, two 64×64 atlases, individual UVs and display-slot transforms. Previous offline inspection described a silver/crimson blade, dark burgundy claw-like guard, bright central accent and branching pommel. Use the source again for exact appearance; this is a design observation, not an asset specification.
- Other representative model element counts from the study: Shockwave 10, Afterburner 16, Primal Spear 21, Void Hammer 30, Warden's Battle Axe 35. Texture sizes vary with need; 32×32 is not a universal upper limit.
- assets/kings/font/hud.json contains eight 1/2/4/8/16/32/64/128 ×5 bitmap strips, with height 5 and ascent -36, plus digit and arrow providers. The same font has paired spacing advances ±1 through ±256. This enables binary-width bar composition if actual advance and inter-glyph spacing are compensated. 20 font definitions, 111 bitmap providers and 20 space providers. gui_t* fonts use altered ascent for text baselines. Nine-slice tooltip metadata includes 32×32 logical dimensions with border 4. Item definitions include model, select, range_dispatch, condition and empty nodes.
- Lessons: prioritize shape before fine pixels, use original material colors, plan GUI title glyph alignment and dynamic state variants. Never copy private-use assignments into an existing registry blindly.

## Glowing Ores: low-resolution material art
410 of 411 PNGs are 16×16; the other is 958×958. assets/minecraft/optifine/emissive.properties defines suffix.emissive=_e. CTM compact examples use tiles 0–4, innerSeams=true. Separate bright masks, small cohesive pixel clusters, limited ramps and clear ore/stone contrast are valuable art principles. Actual emissive/CTM behavior requires appropriate client support, not ordinary vanilla sprites. CC BY-NC-SA license is present; no copied textures.

## AltarSMP: effects and presentation
608 model JSONs contain elements; 438 have exactly one element. This demonstrates widespread use of minimal geometry and state variants, though the count alone does not prove every single-element asset is a flat plane. The pack includes animated texture metadata, screen-overlay fonts, themed tooltip images and sounds. Example tooltip metadata: assets/altarsmp/textures/gui/sprites/tooltip/shadow_blade/shadow_blade_background.png.mcmeta has nine_slice, logical 100×100, border 9, stretch_inner true. Inspect exact PNG/metadata when implementing. Plan textured planes and alpha-cutout effects alongside solid geometry, not as a universal substitute for required volumes. Runtime display behavior is not present in the resource pack.

## SerumSMP: modular geometry and large atlases
- 17,543 elements across model JSON files; repeated model states contribute to the count. 370 PNGs are 64×64, 178 are 16×16, 137 are 32×32 and 11 are 512×512. Large atlas dimensions do not necessarily imply high texel density.
- assets/serumsmp/models/item/sovereign_portal.json: 350 elements, main atlas and named triangle texture regions/files; explicit zero-depth element in the first record and multi-axis x/y/z rotation keys. Use alpha-cutout textured rectangles as an optional visual approximation for angular effects; solid silhouettes still need geometry. New rotation syntax is version-dependent; don't export it to older targets indiscriminately.
- Separate dragon body, wing pivots and claw assets suggest modular composition; their actual server animation is unknown. Model elements and texture atlas choices should support reusable local pivots.
- Equipment definitions include aether_exosuit, aether_flux, hardlight_wings and thruster_pack. hardlight_wings.json maps humanoid texture aether_exosuit and wings texture hardlight_wings. Custom equipment layers need the correct equipment definition, texture path, item component and target version. No evidence of server behavior from pack alone.

## Apply by skill
Model Architect: hybrid planes, explicit UVs, rotation formats and modular assemblies. Texture Architect: measured density and atlas reuse, selective bright masks and restrained palettes. Custom GUI: binary bars, offset fonts and nine-slice. Resource Pack: item dispatch/equipment. Animation Studio: state-model sequencing and strips. Paper Display FX: visual-only textured ItemDisplays plus actual geometry where needed. User handles all in-game checks.
