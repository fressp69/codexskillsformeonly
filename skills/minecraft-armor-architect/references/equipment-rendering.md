# Three separate rendering contexts

Inventory icon: a simple transparent item sprite is often the clearest representation. Held/ground/fixed item: Java item model JSON with actual display transforms, geometry and textures. Worn equipment: vanilla equipment definition and humanoid/leggings texture layers, or supported client-mod entity geometry.

Choose context explicitly. Modern item selectors can dispatch by display context or other supported component values; inspect version and project. A held helmet's geometry does not automatically become its worn geometry. A generic editable full-body model is a design reference, not an equippable resource-pack asset. For actual wear follow the [equipment reference](../../../minecraft-agent-skills/minecraft-resource-pack/references/dispatch-and-equipment.md). Keep editor sources, vanilla runtime layers and any optional mod-dependent assets separated. User checks fit in game.
