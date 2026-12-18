# Troubleshooting and user test plans

## Find the first divergence

Start with expected versus observed behavior, not speculative fixes. Identify the exact machine revision, server, facing, loaded state and initial condition. Ask for the relevant schematic or small failing section when needed, not an unrelated full world export.

Trace in order: trigger → conditioned edge → stored state → scheduled stages → actuator → resulting geometry/entities → reset. At each boundary record expected input, observed input and expected response. A later explosion can originate in an earlier alignment fault.

| Symptom | Discriminating check | Likely next action |
|---|---|---|
| Wire lit, consumer silent | Actual facing/edge, QC, busy state, processing class | Fix the failed interface, not arbitrary power strength. |
| Piston stuck | Power to consumer/above-space versus update absence | Separate QC state from a mechanical obstruction. |
| Load left behind | Sticky pulse duration and recovery sequence | Restore the intended pulse or retrieval stage. |
| Double actuation | Press and release pulses, observer feedback | Filter the correct edge or gate reentry. |
| Stops at a world boundary | Chunk overlay and ticket class | Correct coverage/refresh rather than adding delay. |
| Fails after encasing | Adhesion, power conductivity, wire clearance | Restore required air/support/contact properties. |
| Storage overflows | Throughput/burst rate, blocked outputs, filter reserve | Add correct backpressure or buffer. |
| Only fails after restart | Initialization, memory, entity ownership, loader bootstrap | Supply a supported reset and startup procedure. |
| Fine in vanilla, fails on server | Exact fork/build and relevant plugins/config | Compare documented implementation differences. |

For an order-sensitive mechanism, preserve original orientation and alignment before testing a transformation. For an old tutorial, verify Java versus Bedrock and historical changes before reproducing it more carefully.

## Evidence capture

Use a compact record:

```text
Environment and schematic hash:
Initial state / input sequence:
Expected stage and GT:
First observed difference:
Coordinates, facing, chunk class:
One changed variable:
Result and remaining uncertainty:
```

Prepare user-run checks; do not claim they were executed. Under this repository's workflow, the user operates Minecraft. Offline arithmetic and artifact inspection remain available.

## Acceptance cases by mechanism

| Family | Useful independent cases |
|---|---|
| Door | Open/close repeatedly, held input, early retrigger, obstruction, interrupted cycle, reset; walkable clearance. |
| Flying machine | Launch, both directions if supported, dock/restart, passenger/cargo, maximum load, obstruction, chunk boundary, unload/reload. |
| Storage/crafting | Wrong/empty inputs, partial/full batch, output full, burst load, overflow, conservation, restart. |
| Loader | Owner leaves/dies/logs out, dimensions empty, refresh interrupted, normal server restart, recovery supplies. |
| Cannon/railgun | Control-only documented checks, smallest supported payload, calibration signs/heights/ranges, repeated fire/reset, loading, impact/damage separately. |

Choose checks relevant to the change, not a universal expensive checklist. A timing-only repair still needs repeated cycles; a translation of an order-sensitive cannon needs origin/alignment evidence. One successful operation establishes less than reliable sustained use.

## Recovery discipline

Prefer a documented home/reset sequence. Do not randomly break observers, move a piston or clear entities in a precision build to “unstick” it. Preserve the failing state in a copy when possible. If cleanup is needed, identify the exact machine-owned objects; broad entity deletion can remove unrelated mobs, items and player infrastructure. User authorization for a repair does not make destructive world-wide cleanup necessary.
