# Direct source reference atlas

This is an indexed, reproducible reference library of the eight user-supplied packs studied on 2026-12-01. It stores exact original archive/member paths, hashes, creator/download links where identified, and source-specific observations. It deliberately does not re-host third-party PNGs, models, shaders or packs. [Manifest](manifest.json) lists selected original texture assets. [Model and configuration references](model-and-config-references.md) points to exact JSON/JEM/GEO and metadata examples. Use the relevant entries before designing new assets.

## Reopen the original pixels

Place your own copies of the named ZIP archives in a directory outside the repository. Run from the repository root:

```sh
python skills/minecraft-resource-pack-study/scripts/reference-sheets.py --packs /path/to/packs --out /path/to/local-reference-sheets
```

Requires Python and Pillow. Generates one labeled contact sheet per available pack, directly from source pixels (nearest-neighbor, frame 0 for explicitly identified strips). Reports missing packs, differing archive hashes and missing members; never guesses a replacement. FurfSky is decoded through the existing CATS reader. All output is local study material, not game artwork or runtime validation. Do not commit generated sheets or original assets without the relevant permission. For selected model IDs use render-pack-model.py, not an AI concept. For JEM/GEO inspect actual transforms and use a compatible editor; the cuboid renderer is not a rig interpreter.

## Choose references by goal

| Goal | First source examples |
|---|---|
| Item sprite and pixel clusters | FurfSky Shadow Fury, Terminator |
| Animated accents | FurfSky Hyperion, Aspect of the Void |
| 3D weapon silhouette and UV atlas | Kings Lifestealer |
| Thin effects and alpha-cutout geometry | Altar Blight Ring and Gold Whirlwind; Serum Sovereign Portal |
| GUI typography and HUD | Kings binary-width power bar |
| Modular menus and themes | FurfSky Mining Skill backgrounds and collection connector tiles |
| Tooltip theme | Altar Shadow Blade, Kings Lifestealer |
| Wearable armor | Just 3D Armors player JEM and conventional equipment textures; FurfSky Divan helmet variants |
| Restrained armor coverage | Minimal Armor |
| Glow and special material alpha | Glowing 3D Armor, Glowing Ores, FurfSky Hyperion composite |
| Modular equipment | Serum dragon parts and Hardlight Wings |

## Source ownership

FurfSky official downloads: https://furfsky.net/downloads ; exact release listing: https://modrinth.com/resourcepack/furfsky-reborn/version/v2.0-pre.3 . Original artwork is not licensed here. Other verified publisher links are in the manifest. Glowing Ores by GridExpert includes a CC BY-NC-SA 4.0 license in the supplied archive; reuse must meet its terms and is not assumed for a potentially commercial server. Kings, Altar and Serum authorship/version metadata is from the supplied pack; no verified redistribution grant or official download link was established. Where a source link is missing, use the user's original archive. Keep source citations in future design notes. Do not treat the repository license as applying to third-party art.

## Persistent private source access

See [private asset library](private-asset-library.md) for the proposed separate connected repository, exact path layout and small lookup indexes. Verify access first; original third-party artwork remains excluded from this public repository.
