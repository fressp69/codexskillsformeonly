# codexskillsformeonly
codex skills for me only.

## Skill routing for Minecraft / SkillsSMP

For **every Minecraft-related request only**, follow [AGENTS.md](AGENTS.md): consult this index and the relevant skills first, briefly tell the user which skills will be used and for what, then implement. Read only needed references. This is a connected-GitHub reference library, not a native skill installation.

| Task | Start here |
|---|---|
| Java 1.21.11 redstone, compact original designs, exact schematics, material farms, wind-charge capture, wolf deployment and cannons | [minecraft-redstone](skills/minecraft-redstone/SKILL.md) |
| Analyse uploaded resource packs, identify actual models, learn reusable design techniques | [minecraft-resource-pack-study](skills/minecraft-resource-pack-study/SKILL.md) |
| Wearable armor, helmets, layered geometry, equipment textures and static armor previews | [minecraft-armor-architect](skills/minecraft-armor-architect/SKILL.md) |
| Custom GUI, inventory menus, Fabricator, skill tree, class selection, HUD, GUI previews | [minecraft-custom-gui](skills/minecraft-custom-gui/SKILL.md) |
| Resource-pack models, textures, fonts, sounds | [minecraft-resource-pack](minecraft-agent-skills/minecraft-resource-pack/SKILL.md) |
| Pixel art and concept raster assets | [minecraft-imagegen](minecraft-agent-skills/minecraft-imagegen/SKILL.md) |
| Paper Java plugins | [minecraft-plugin-dev](minecraft-agent-skills/minecraft-plugin-dev/SKILL.md) |
| Java Blockbench 3D cuboids, editable .bbmodel, offline model previews | [blockbench-model-architect](skills/blockbench-model-architect/SKILL.md) |
| UV density, atlas design, UV extraction and texture conversion | [blockbench-texture-architect](skills/blockbench-texture-architect/SKILL.md) |
| Texture animation, flipbook conversion and APNG previews | [blockbench-animation-studio](skills/blockbench-animation-studio/SKILL.md) |
| Weapon Blockbench assets | [minecraft-weapon-art-and-combat](skills/minecraft-weapon-art-and-combat/SKILL.md) |
| Display entities and VFX | [paper-display-fx](paper-display-fx/SKILL.md) |
| Structures | [minecraft-structure-architect](structure-architect/minecraft-structure-architect/SKILL.md) |

See [general usage boundaries](minecraft-agent-skills/README.md). For GUI work, generate offline previews automatically if possible; the user performs validation and in-game checks.

Blockbench source provenance and license: [attribution](skills/blockbench-source/ATTRIBUTION.md). For supported models generate offline previews from actual .bbmodel geometry; the user handles final validation.

## Original resource-pack references

[Direct source reference atlas](skills/minecraft-resource-pack-study/references/source-atlas/README.md) — exact asset paths, eight archive hashes, official links where known, and local source-art contact sheet generation. Consult relevant examples before creating complex Minecraft assets.
