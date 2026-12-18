# Timing and Java update traps

1 GT is nominally 50 ms at 20 TPS; 1 RT means 2 GT. RT is a design unit, not a promise that everything updates only on even GT. A 4 RT repeater delays 8 GT; under steady 10 TPS that is approximately 0.8 seconds. Client FPS does not measure server TPS. [Redstone mechanics](https://minecraft.wiki/w/Redstone_mechanics)

Separate latency (edge-to-response), pulse width (time high), period (start-to-start), duty cycle and cooldown. Delays add along a path; parallel paths require their difference. An edge can arrive on schedule yet be too short or hit a busy actuator.

Java updates are not one simultaneous electrical solve. Neighbor notifications, scheduled ticks, piston block events, block-entity ticks and entity ticks interact. Phase/order can explain apparently simultaneous signals acting sequentially. [Graduate Texts in Minecraft](https://pdf.techmc.wiki/gtmc-en.pdf) explains scheduling; an educational phase diagram is not an unconditional guarantee across server implementations.

## QC versus update detection

Java pistons, droppers and dispensers can respond to power that would activate the space above them, even when that space is air. They need an appropriate update to reevaluate. Crafters do not share this QC rule. A piston apparently stuck after source removal may need an update; an update does not itself invent power. BUD describes detection of an update/state discrepancy, not a separate power type. [Quasi-connectivity](https://minecraft.wiki/w/Quasi-connectivity)

Diagnose by marking the consumer and the imaginary consumer above, tracing both power paths (including elevated diagonal sources), removing the suspected source, and applying a controlled neighboring update. Compare power-state and update-state explanations. Indiscriminately adding redstone blocks can alter several conditions at once; inspect a copy instead.

## Pulse vocabulary

| Term | Contract to establish |
|---|---|
| Edge detector | Rising, falling, or both? Does release retrigger? |
| Monostable/limiter | Accepted edge, output width, recovery interval and retrigger behavior. |
| Extender | Minimum input, output duration, whether a new edge extends or restarts. |
| Zero tick | A transition within one GT with meaningful order; not free processing or a universal crop-growth exploit. |
| Sticky-piston block spit | A sufficiently short pulse can leave the moved block behind; long pulses are not interchangeable. |

[Pulse circuits](https://minecraft.wiki/w/Pulse_circuit) offers alternatives. For narrow timing, specify the concrete Java circuit, delays and orientation. An observer replacement can alter both width and accepted edges.

## Robustness

Use explicit stage separation/handshakes when compact same-tick ordering is unnecessary. When exploiting order, retain compass direction, schematic origin and subchunk position; test rotations, mirrors and translations individually. Some circuits are location-sensitive, but not all redstone is.

For restart behavior inspect stored state, scheduled transitions, piston movement, inventories and entities separately. Prefer a quiescent reset state. Persistent blocks alone do not prove that every running phase survives save/reload.
