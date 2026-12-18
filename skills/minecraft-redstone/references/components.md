# Component engineering reference

Each entry is a behavior contract for selection/diagnosis. Follow individual sources for item-specific exceptions.

## Signal path

| Part | Contract and practical implication |
|---|---|
| Dust | Strength 0–15; wire loses strength along a run. Inspect shape, connections, supports and vertical clearance. Dust can weakly power a conductive block; that block can activate consumers without serving as a wire repeater. |
| Conductive block | Strong and weak power differ. Do not infer conductivity from visual fullness; honey/glass cannot replace ordinary conductive stone in Java wiring. |
| Repeater | Rear input, front output, powered output restored to 15. Selectable 1–4 RT delay. A powered repeater/comparator aimed into its side locks its current output; side dust is not equivalent. |
| Comparator | A = rear strength, B = larger side strength. Compare outputs A if A >= B, otherwise 0; subtract outputs max(A-B,0). Preserves analog strength rather than boosting all nonzero inputs. Container readout depends on stack capacities and occupancy. |
| Torch | Inverts power on its attachment block; typically 2 GT state-change delay. Short pulses and phase need care. Fast feedback can cause temporary burnout; avoid an unbounded torch oscillator as a precision clock. |

Evidence: [dust](https://minecraft.wiki/w/Redstone_Dust), [conductivity](https://minecraft.wiki/w/Conductive_block), [repeater](https://minecraft.wiki/w/Repeater), [comparator](https://minecraft.wiki/w/Comparator), [torch](https://minecraft.wiki/w/Redstone_Torch).

## Edges, state, motion

| Part | Contract and diagnostic cue |
|---|---|
| Observer | Face detects; red-dot rear outputs. Java observes block-state changes, not arbitrary internal inventory/NBT changes. Ordinary response: 2 GT delay, then 2 GT pulse. Opening and closing a door can both produce events; not automatically a rising-edge filter. |
| Copper bulb | A fresh power edge toggles lit state; held power does not toggle repeatedly. Comparator reads lit=15/unlit=0 independently of oxidation brightness. Bulb is nonconductive. An observer also sees powered-state changes, so its output is not simply the stored bit. |
| Piston/sticky piston | One moved assembly is limited to 12 blocks. Sticky retraction normally pulls a block; sufficiently short Java pulses can leave it behind. Check adhesion, obstruction and immovability. Chests, hoppers and crafters are immovable by vanilla Java pistons; Bedrock container movement does not apply. |
| Slime/honey | Adhesion creates a movement graph. Slime and honey do not stick together, allowing adjacent independent modules. Nearby movable decoration can silently add to load. Honey does not conduct Java redstone power. |

Evidence: [observer](https://minecraft.wiki/w/Observers), [bulb](https://minecraft.wiki/w/Copper_Bulb), [piston](https://minecraft.wiki/w/Piston), [slime](https://minecraft.wiki/w/Slime_Block), [honey](https://minecraft.wiki/w/Honey_Block).

## Inputs and sensors

| Family | Selection rule |
|---|---|
| Lever/button | Level versus timed pulse. Wooden buttons can react to projectiles; material substitutions matter. Provide reset separately if a short pulse is insufficient. |
| Plates/tripwire | Occupancy/crossing; eligible entities and analog/count behavior depend on variant. A trigger staying high can prevent new edges. |
| Daylight detector | Environmental analog input; inversion and thresholds need deliberate selection. Use hysteresis if fluctuating light must not chatter. |
| Target | Impact strength depends on hit location; center can yield 15. Useful for aim input and wire redirection, not identity detection. |
| Sculk/calibrated sensor | Detect vibration events, not arbitrary nearby entities. Calibration filters frequency using the amethyst-side input; frequency differs from strength. Calibrated sensor: 16-block range, 10 GT active and 10 GT cooldown. Travel and wool occlusion affect timing. |
| Comparator-readable blocks | Lecterns, composters, cauldrons, beehives and item frames expose different quantities. Do not apply container fullness to everything. New shelves/statues also need their own readout rules. |

Evidence: [component index](https://minecraft.wiki/w/Redstone_component), [target](https://www.minecraft.net/en-us/article/block-week--target), [calibrated sensor](https://minecraft.wiki/w/Calibrated_sculk_sensor). Consult each input's page before depending on exact pulse duration or eligibility.

## Inventory and outputs

- **Hopper:** power locks its own transfers; another hopper can still push into it or pull from it. Locked is not immutable. Normal transfer cooldown is 8 GT, nominally 2.5 items/s per basic stream at 20 TPS. Item pickup and hopper minecarts differ. [Hopper](https://minecraft.wiki/w/Hopper)
- **Dispenser/dropper:** repeated operations need activation edges. Dispenser normally responds after 4 GT, chooses an occupied slot, and uses certain items; dropper ejects ordinary items or inserts into containers. They are not interchangeable in launchers/loaders. [Dispenser](https://minecraft.wiki/w/Dispenser), [dropper](https://minecraft.wiki/w/Dropper)
- **Crafter:** occupied or disabled slots contribute one comparator strength each, yielding 0–9 regardless of ingredient stack size. Disabled slots block insertion. Output exits front; a hopper below takes ingredients. No dropper/dispenser QC. Shaped recipes need their actual pattern. [Crafter](https://minecraft.wiki/w/Crafter)
- **Rails/carts:** powered rails propel/brake, detectors report carts and allow inventory readout, activators invoke cart-specific behavior. Entity motion needs entity processing. Normal-minecart tutorials do not establish experimental-physics behavior. [Minecarts](https://minecraft.wiki/w/Tutorial:Minecarts)
- **Doors, trapdoors, gates, lamps, note blocks, bells:** select mechanical, visual or audio feedback deliberately. Note-block support/clearance affects sound; observer readback may create feedback. Lamp response is not a precision proxy for every actuator. [Component index](https://minecraft.wiki/w/Redstone_component)
