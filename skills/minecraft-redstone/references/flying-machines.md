# Slime/honey flying machines

## Working model

A flying engine alternates push/pull actions so its own trigger and actuator arrangement advances through the world. Observers turn changed block states/movement-related transitions into pulses; sticky-piston short-pulse behavior can be part of the cycle. Slime and honey distribute forces through separate adhesion groups. The engine is a state machine with geometry, not simply “two observers facing pistons.” [Flying-machine tutorial](https://minecraft.wiki/w/Flying_machine)

Use the exact Java layout for the desired direction and docking behavior. Basic one-way engines, reversible engines, four-way vehicles, vertical elevators, sweepers, tunnel bores and large transport arrays have different control requirements. Do not substitute a Bedrock build by changing only its piston type.

## Assembly analysis

For each motion phase, build an adhesion graph whose nodes are moved blocks and whose edges are slime/honey contacts. Separate modules at honey/slime interfaces; include plain blocks carried between contacts. Count the actual moved set per pushing piston, not the entire visible craft or merely the slime blocks. One module exceeding 12 can stop a large array even when all others are legal.

Check the swept volume, not only starting occupancy. Decorative walls, terrain, docks, leaves, water and world limits can change interactions. Use deliberate non-sticking/immovable docking surfaces chosen from verified Java block behavior. Obsidian is a common hard stop, but the controller still needs an intentional restart/reversal action.

Define detector face and output face for every observer. Arrows/textures can be misread in rotated images; resolve block state explicitly. An active observer moved during a phase need not behave like an inactive stationary observer.

## Controller and dock contract

Specify launch input edge, travel direction, allowed load, stop method, restart input and recovery from interrupted travel. A dock must stop the correct phase and not accidentally retrigger an observer repeatedly. Reversal may require moving a control block or selecting a different engine; reversing a repeater arrow does not reverse a vehicle.

Treat transported entities separately from transported blocks. Honey can carry passengers through contact behavior, while slime can launch/displace entities; neither guarantees safe seating, cargo retention or chunk loading. Stationary Java container transport needs an allowed mechanism: a vanilla piston does not move an ordinary chest just because it is attached to slime.

## Loading and application layers

Read [chunk engineering](chunks.md). A machine cannot finish moving through an entity/block-processing gap by wishful propagation. Include dock, travel corridor, loader refresh and ownership in the plan. Large arrays can shear when some modules tick and others stop; avoid describing them as restart-safe without interrupted-phase tests.

For sweepers and farms, calculate harvest coverage and collection separately. For tunnel bores, add drilling payload, obstruction response, fluid behavior and reload/reset. A TNT-duping module introduces server-policy and implementation dependencies; a dispenser-fed machine introduces consumables and reload. Do not silently replace either variant.

## Existing study routes

- [ilmango, Basics of Slimeblock Flying Machines Tutorial](https://www.youtube.com/watch?v=UoqGvhLiG9A): creator source for engine fundamentals and observer-based slimestone. Located through description metadata; no frame-by-frame reconstruction made here.
- [ilmango, Player Controlled Direction Changing 2 Way Flying Machine](https://www.youtube.com/watch?v=hVOZb0XV1QY): creator describes direction control by adjusting a minecart position. This is a distinct input/control technique, not proof that every two-way engine accepts that input.

These older creator examples are study starting points, not 1.21.11 compatibility certificates. Obtain the actual layout/world before delivering an exact reconstruction. Test startup, travel in each direction, docking, repeated restart, added payload, obstruction and unloading as separate cases.
