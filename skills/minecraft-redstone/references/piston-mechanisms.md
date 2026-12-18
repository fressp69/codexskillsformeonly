# Doors, extenders and moving structures

## Motion first

For each actuator state, draw piston bases, heads, carried blocks, empty clearance and attachment contacts. Mark the walkable aperture and where blocks are stored when open. Include wall/floor/ceiling decoration in the collision graph; a working naked mechanism may fail after encasing it.

Classify the user's door: ordinary iron door, simple opposed sliding pistons, flush entrance, hipster/floor door, vault/spiral, seamless large aperture, or multi-extender design. Aperture size is not mechanism bounding size. Requesting a 3×3 opening does not authorize a 3×3 total footprint assumption. [Mechanisms catalog](https://minecraft.wiki/w/Tutorial:Mechanisms), [official hidden-door examples](https://www.minecraft.net/en-us/article/how-build-hidden-doors).

## Double-extender reasoning fixture

Original **logical sequence**, not a ready-wired extender. Let rear sticky piston R at x=0 push east, front sticky piston F initially at x=1 face east, and block B start at x=2. All share y/z. Keep the line clear through x=4 and power each piston in its current position using a designed controller.

| Stage | R | F | Key position |
|---|---|---|---|
| Home | Retracted | Retracted | F=1, B=2 |
| Extend base | Extended | Retracted | F=2, B=3 |
| Extend tip | Extended | Extended | B=4 |
| Retract tip | Extended | Retracted | B=3 |
| Retract base | Retracted | Retracted | F=1, B remains 3 |
| Reacquire | Retracted | Pulse F through a full normal cycle | F pushes into empty x=2, then pulls B from 3 to 2 |

Why the extra cycle: pulling F home does not automatically pull a separated B along. R cannot move F while F is extended. The final F pulse must permit normal sticky retraction rather than intentionally spitting its load. Use generous stage separation for a teaching build; derive exact GT from a selected implementation, not this state table. [Piston uses/extenders](https://minecraft.wiki/w/Tutorial:Piston_uses), [piston circuits](https://minecraft.wiki/w/Redstone_circuits/Piston).

## Building a complete door

1. Choose the simplest mechanism meeting aperture and concealment requirements. A lever-operated iron door needs no piston timing; an opposed 2×2 slider needs less control than a flush 3×3 center-block storage system.
2. Produce layer coordinates and an air/clearance mask. For each piston compute its moved group, including stuck decoration. Stay within the 12-block movement limit and target-version immovability rules.
3. Design open and close sequences independently. Opening is not generally obtained by reversing the input timer. Center-block retrieval, temporary storage and block-spitting modules can require additional transitions.
4. Route direct power and intended QC explicitly. Isolate branches where one actuator's power can leak into another. Add input conditioning and busy gating for a button or proximity sensor.
5. Provide a known home state and recovery for lost power, retrigger or obstruction. Supply material counts from the final layout; include supports, service clearance and control circuitry.

## Diagnostic patterns

| Symptom | First checks |
|---|---|
| Center block remains behind | Retraction/reacquire sequence, final pulse width, correct sticky piston. |
| Piston stays extended after opening | Direct/QC power still present versus missing update; trace above-space power. |
| Works once, fails second cycle | Reset state, duplicated observer edge, piston still busy at next trigger. |
| Only one side moves | Wire strength, repeater facing/delay, lock input, unloaded boundary. |
| Naked build works, decorated build fails | Adhesion and immovable contacts; conductivity/support substitutions. |
| Rotation breaks it | Preserve original orientation and compare update order before optimizing. |

Elevators and bridges add passenger clearance, arrival alignment and docking; design interlocks around their specific motion. Do not present this door sequence as an elevator controller.
