---
name: minecraft-resource-pack-study
description: "Study uploaded Minecraft Java resource packs as design references. Catalogue all assets, trace item definitions to actual models and textures, render representative models, extract reusable visual/technical patterns for future modelling, textures, animation, GUI/HUD and VFX. Never redistribute reference assets without permission."
---

# Minecraft Resource Pack Study

Use when the user supplies a pack or asks what an actual asset looks like. Read the root AGENTS.md and relevant specialized skills first. Source inspection is mandatory: filenames and item names alone do not establish appearance.

1. Open the supplied ZIP read-only (do not execute bundled scripts or extract arbitrary paths). Record pack metadata, namespaces, file counts, models with elements, element counts, PNG sizes, item definitions, font providers, animation metadata, equipment, sounds, shaders and client-mod conventions. Use [catalogue script](scripts/catalogue-pack.py) and [inspection workflow](references/inspection.md).
2. Trace a selected item definition through model references, conditions, selectors, inheritance and texture aliases. Distinguish inventory/held/ground variants. If a state is unknown, list possibilities instead of assuming a model. Use actual source data, not a web image.
3. Render supported exported Java model JSON with [render-pack-model.py](scripts/render-pack-model.py), which adapts the pack model to our existing offline cuboid renderer. Inspect broad-face, side, top and isometric views plus texture art as needed. A preview is not a game screenshot and cannot establish gameplay behavior. No acceptance validator or live client.
4. Compare representative assets at actual pixel scale. Separate silhouette/geometry, color clustering, UV density, texture reuse, transparency, state variants and mod dependencies. For GUI/HUD, inspect provider metrics and actual PNGs; for animation, inspect frame dimensions/order/timing. Distinguish measured observations from design recommendations and unverified inference.
5. Summarize useful original design principles and link to relevant skills. Read [four-pack findings](references/four-pack-findings.md) for prior reference observations, not as a substitute for opening the actual pack when available.
6. If authorized to update the skill repo, retain only original written methodology, measurements and original helper scripts. Do not commit supplied models, textures, sounds, pack archives or generated source-derived previews without redistribution permission. Study assets remain local.

For modelling see [Model Architect](../blockbench-model-architect/SKILL.md); texturing [Texture Architect](../blockbench-texture-architect/SKILL.md); GUI [Custom GUI](../minecraft-custom-gui/SKILL.md); animation [Animation Studio](../blockbench-animation-studio/SKILL.md); runtime VFX [Paper Display FX](../../paper-display-fx/SKILL.md). Use only the relevant references.

## Additional source formats and armor study

For user-supplied CATS v1 or .cats.zip, use scripts/cats-to-study-zip.py SOURCE --out LOCAL-STUDY.zip before running the catalogue tool. This is a local inspection copy only; do not redistribute it. The reader follows the public CATS specification and does not execute mods. Inspect [armor and FurfSky findings](references/armor-and-furfsky-findings.md), then [Armor Architect](../minecraft-armor-architect/SKILL.md) for JEM/GEO interpretation, vanilla equipment boundaries and static previews. Do not imply that reading a CATS file enables Catharsis rendering.

## Direct source reference atlas

Before complex original visual asset work, consult [source atlas](references/source-atlas/README.md) and the exact example paths. Reopen the user's original archives or obtain an authorized publisher copy when needed. Use scripts/reference-sheets.py to reproduce local source PNG references, not unrelated web images. No original artwork is stored in the repository.
