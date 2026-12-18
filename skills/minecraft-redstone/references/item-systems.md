# Storage, transport, crafting and farm control

## Inventory arithmetic

For an ordinary N-slot container, compute each occupied slot's fraction of its own stack capacity. If empty, comparator output is 0; otherwise `floor(1 + 14 * sum(slot fractions) / N)`. A sword in a slot and a single cobblestone do not have the same fraction. Special readable blocks and crafters use different mappings. [Comparator](https://minecraft.wiki/w/Comparator)

For throughput, identify the slowest sustained stage and burst capacity. A standard hopper stream's nominal 2.5 items/s is not a guarantee that every arriving water-stream entity will be caught. Cooldowns, stack grouping, pickup position, buffers and parallelization matter. A hopper being locked does not prevent another inventory mechanism altering its contents. [Hopper](https://minecraft.wiki/w/Hopper)

## Mechanism families

| System | Design work that changes the result |
|---|---|
| Single-item sorter | Exact filter inventory and stackability; separate filter reserve from incoming items; validate adjacent-slice overflow behavior. |
| Multi-item sorter | Assignment memory, request order, return path and overflow; no universal five-slot filter recipe. |
| Bulk/shulker storage | Container replacement, full detection, empty-box supply, jam handling and item recovery. |
| Item elevator | Droppers require edges and input buffering; bubble/water streams move entities and need suitable processing. |
| Minecart loader/unloader | Brake/hold state, inventory-complete criterion, departure pulse and occupancy protection. |
| Automatic crafting | Ingredient identity/ratio, shaped slot pattern, disabled slots, readout threshold and output backpressure. |
| Brewing | Bottle positions, ingredient order, fuel, stage completion and recipe variants; separate recipe correctness from redstone sequencing. |
| Farm controller | Growth/production conditions, harvest timing, item collection, input replenishment and storage overflow. |

For a classic stackable-item filter, “41 target items plus four one-item renamed fillers” is meaningful only in a matching validated layout with 64-stack items and its intended comparator threshold. Do not propagate those numbers to a different sorter or 16-stack/nonstackable items. Choose a concrete design from [hopper tutorials](https://minecraft.wiki/w/Tutorial:Hopper) before promising overflow safety.

## Crafter workflow

Disable unused recipe slots, keep the shaped pattern valid, then determine what comparator level means ready for **this** recipe. Nine means every slot is occupied or disabled; it does not prove correct item identity or enough reserve for multiple crafts. The output faces forward; a hopper below drains ingredients. Use a new activation edge per attempt and prevent firing before the grid is ready. [Crafter](https://minecraft.wiki/w/Crafter), [crafter tutorial](https://minecraft.wiki/w/Tutorial:Crafter)

Multi-ingredient factories need proportioning and sequencing, not just a fast clock. Provide an output-full policy: halt/refill later, divert overflow, or explicitly allow ejection. Prevent disabled-slot changes from falsely appearing as readiness during initialization.

## Integration and troubleshooting

Make input source, conversion stages and storage independently observable. If material vanishes, inspect accidental dispensing, extraction from a crafter, overflowing streams and unloaded entity paths before assuming a recipe bug. If output is wrong, verify actual registry recipe and slot arrangement before retiming the machine.

For farms distinguish random-tick growth, scheduled actions, block-entity work and mob AI/spawning. Use [the 1.21.11 version boundary](java-1.21.11.md) before recommending a remote loader. Bees, villagers, hostile mobs and crops do not all share one proximity rule. Mechanisms based on outdated zero-tick growth exploits need a currently supported replacement, not a claim that every rapid observer clock accelerates growth.

Ask the user to test a partial batch, full batch, empty input, one missing ingredient, full output, wrong item, sustained load and restart. Record item conservation where meaningful: starting input + supplied input = stored input + products/byproducts + intentional losses. This catches failures that a blinking clock cannot reveal.
