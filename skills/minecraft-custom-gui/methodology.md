# GUI production methodology

## 1. Define the job

Record target Minecraft/Paper version, client mod policy, menu type, rows, interaction model, existing namespace and desired art direction. Inspect actual source and approved assets. Distinguish a chest inventory overlay, a vanilla dialog (version-specific), a global vanilla texture replacement, HUD, or a real client-mod screen.

## 2. Design around the real interaction

Use zero-based raw top-inventory slots as the contract. Name actions semantically (e.g. craft, back, next, locked). Map each visible button to its actual slot(s); use several slots for large buttons only if each has the intended handler. Do not promise free-positioned clickable areas on vanilla chest screens.

Design a visual hierarchy: recognizable header, clear main action, restrained decoration, consistent margins, state icons, material requirements, concise labels and a visible return path. Use color plus shape/text for states, not color alone. Avoid important content under item counts, tooltip regions or the cursor.

## 3. Compose approved assets

Keep background, separators, frames, icons, labels and state overlays editable. Pick native logical dimensions rather than forcing a square item texture convention on a rectangular GUI. Use integer pixel coordinates, real alpha and nearest-neighbor enlargement. Keep background overlay geometry and actual text separate if text is dynamic. Do not repaint approved art silently.

## 4. Preview and handoff

Use one JSON layout manifest to place panel, overlays, icon PNGs and optional labels; derive the slot map from the same rows and indices used in the plugin. Run the preview renderer for each requested visual state. Give a clean preview and optionally an annotated one. The renderer is offline compositing; title baseline, font advances, tooltip rendering, client scaling and resource-pack loading are not simulated. User does all validation in Minecraft.

Deliver game-ready PNGs/font/model definitions, editable sources when available, layout manifest, preview PNGs and integration changes as requested. Never ship the schematic preview as the actual pack texture. Keep art-only and code changes distinct.
