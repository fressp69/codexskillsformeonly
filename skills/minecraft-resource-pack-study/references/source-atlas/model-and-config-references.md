# Exact source model and configuration references

Paths below are original archive members, not copied model files. FurfSky paths are inside pack.cats, including overlay directory prefixes. Use the matching archive hash in manifest.json. Reopen exact files before claiming visual details. These notes distinguish observed values from original-design recommendations.

## FurfSky Reborn v2.0-pre.3

- Animation: `item_melee/assets/item_melee/textures/item/hyperion.png.mcmeta` contains animation frametime 2, paired with hyperion.png (16×448). Follow `item_melee/assets/skyblock/items/hyperion.json` to the base model. Study selected frame differences and hold static art steady.
- Layered emission: `emissive_item_melee/assets/skyblock/items/hyperion.json` is a composite of hyperion, hyperion_backlight and hyperion_emissive model IDs under emissive_item_melee:item/. Their model JSONs are under `emissive_item_melee/assets/emissive_item_melee/models/item/`. Backlight has 1 element at light_emission 3; emissive has 11 at 15. Inspect shading and version support. This does not illuminate the world.
- Helmet variant distinction: `legacy_divan/assets/legacy_divan/armors/divan_helmet.geo.json` has 2 cuboids, whereas `helmet_model/assets/helmet_model/armors/divan_helmet.geo.json` has 4 (two inflated 8×8×8 head cubes plus two zero-depth 7×14 planes rotated ±22.5° about Y). Newer geometry declares 64×64 logical texture dimensions, head pivot [0,24,0], inflation .75 and 1.04688 for the head layers. Its down-face UV can have negative height; do not normalize mirrored spans. Examine corresponding `helmet_model/assets/skyblock/catharsis/armors/divan_helmet.json`. These are head-bound custom geometry, not an entire body rig.
- GUI: `gui_skyblock_gui/assets/fsr/catharsis/guis/skills/mining/1.json` and `gui_skyblock_gui/assets/fsr/catharsis/gui_modifiers/skills/mining/1.json`. The four backgrounds are in theme_light, theme_dark, theme_darker and theme_legacy under assets/fsr/textures/gui/sprites/gui_modifiers/skills/mining/1.png. Keep actual vanilla slot coordinates; Catharsis GUI behavior is not vanilla.
- Progression: `gui_skyblock_gui/assets/fsr_generated/catharsis/gui_modifiers/collections/foraging/oak_log.json` and the matching reusable foraging connector artwork under assets/fsr_generated/textures/item/collections/foraging/{unlocked,unlocking}/. Study path shapes and states, not copied pixels.

## Kings Weapons Pack

- `assets/kings/items/lifestealer.json` → `assets/kings/models/item/lifestealer.json`: 52 elements, two 64×64 atlases (lifestealer_0 and lifestealer_1). Render concrete ID kings:item/lifestealer; examine front and opposite sides. Use the silhouette/texture economy, not the exact model as a template to copy.
- `assets/kings/font/hud.json`: power_bar_1 through power_bar_128 PNGs of binary widths, 5-pixel logical height, ascent -36; spacing providers include ±1 through ±256. Study actual font advances before placing original bar segments.
- `assets/kings/textures/gui/sprites/tooltip/lifestealer_background.png.mcmeta`: pair with lifestealer background/frame images; study scaling independently of inventory geometry.

## AltarSMP + MythicWeapons

- `assets/mythicweapons/models/vfx/vfx_gold_whirlwind.json`: one element referencing mythicweapons:vfx/vfx_gold_whirlwind_texture. Inspect PNG and .mcmeta at assets/mythicweapons/textures/vfx/vfx_gold_whirlwind_texture.png(.mcmeta). Thin transparent artwork can convey a large visual effect.
- `assets/mythicweapons/models/vfx/blight_ring.json`: 50 elements; inspect UVs and transparency. Render mythicweapons:vfx/blight_ring if supported by the offline renderer.
- `assets/altarsmp/textures/gui/sprites/tooltip/shadow_blade/shadow_blade_background.png.mcmeta`: nine_slice, width/height 100, border 9, stretch_inner true. Inspect actual texture and compose original scalable artwork.

## SerumSMP

- `assets/serumsmp/models/item/sovereign_portal.json`: 350 elements with explicit zero-depth geometry and multi-axis rotations; references serumsmp:item/sovereign_atlas and separate triangle textures. Render serumsmp:item/sovereign_portal; inspect rotation/alpha limitations.
- `assets/serumsmp/models/item/dragon_lwingpivot.json`: inspect modular asset origins; resource pack alone does not establish animation logic.
- `assets/serumsmp/equipment/hardlight_wings.json`: separate humanoid and wings layer textures. Inspect supported item component and target version.

## New Glowing Ores (GridExpert)

- `assets/minecraft/optifine/emissive.properties` and `assets/minecraft/optifine/ctm/ores/diamond_ore/connect.properties`: emissive suffix and compact connected-texture configuration. Compare 0.png and 0_e.png. Client-dependent. CC BY-NC-SA 4.0 license is supplied; no asset bytes committed.

## My Minimal Armor

- `assets/minecraft/textures/entity/equipment/humanoid/diamond.png` and `assets/minecraft/textures/entity/equipment/humanoid_leggings/diamond.png` plus legacy paths assets/minecraft/textures/models/armor/diamond_layer_1.png and diamond_layer_2.png. Compare alpha coverage at native resolution. No explicit model geometry in this pack.

## Glowing 3D Armor (Tixul)

- `assets/minecraft/items/diamond_helmet.json`: enchantments component condition; GUI/ground/fixed select vanilla diamond helmet item model, other contexts use item/armor/diamond/helmet or item/enchanted/armor/diamond/helmet. These are held-item representations, not worn entity geometry.
- `1-21-11/assets/minecraft/shaders/core/entity.fsh` and rendertype_item_entity_translucent_cull.fsh in the same directory; compare actual shader branch conditions with alpha histogram of `assets/minecraft/textures/entity/equipment/humanoid/e_diamond.png` and diamond.png. Preserve special alpha values; never blindly apply the source shader to a different version.

## Just 3D Armors

- `assets/minecraft/items/diamond_helmet.json`: display-context selector inside enchantments condition; GUI/ground/fixed use standard icon; fallback model item/dia_helm or item/dia_helm_ench.
- `assets/minecraft/models/item/dia_helm.json` (20 elements) and dia_helm_ench.json (34): held-item geometry.
- `assets/minecraft/optifine/cem/player_helmet.jem`: actual worn entity model with player part attachment and layered boxes. Read nested transforms and sizeAdd; requires compatible client CEM features.
- `assets/minecraft/shaders/core/entity.fsh`: source-specific material handling, not a universal alpha rule.

For creative application, follow the linked skills and use original art, not copied reference textures or model JSON. No automated acceptance checks.
