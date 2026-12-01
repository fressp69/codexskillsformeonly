# Custom HUDs on vanilla Java clients

Choose the least invasive native surface that fits the feature: action bar for short status, boss bar for persistent progress, title/subtitle for brief alerts, scoreboard for text rows, or inventory menu for interaction. Use custom bitmap glyphs and the existing font registry to add icons, progress segments and status symbols. Keep normal-font numbers/text separate from icon-font components.

A resource pack changes visuals, not game state. Server code supplies actual health, energy, cooldown, ability or progression data. Update on meaningful state changes or a bounded shared scheduler; avoid spamming packets or creating a separate unbounded task for each indicator. Coordinate ownership of each surface so independent systems don't overwrite one another. Remove owned bars/tasks when no longer relevant and preserve unrelated HUD state.

Example: Engineer ability cooldown HUD uses an icon glyph, normal-font remaining seconds, and a small pre-rendered segmented meter. Use consistent states (ready, cooling, unavailable), not color alone. Positioning is constrained by the native surface, client GUI scale and screen size. Don't claim arbitrary anchored HUD widgets or independent click zones without a compatible client mod or other explicit supported facility.

Use the preview renderer's free canvas mode to composite a HUD illustration at a chosen logical resolution. It does not reproduce actual client HUD anchoring or font metrics. User handles in-game verification.
