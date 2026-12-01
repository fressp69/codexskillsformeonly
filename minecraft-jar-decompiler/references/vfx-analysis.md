# Visual effects analysis

Trace the effect across its trigger, helper classes, scheduled task, configuration and assets. Search verified source for `ItemDisplay`, `BlockDisplay`, `TextDisplay`, `Transformation`, interpolation, teleport duration, quaternion, particles, dust options, sounds, ray tracing, bounding boxes and cleanup. Names vary; inspect call sites and constructors rather than relying only on keyword matches.

For a display entity effect, record entity type and visibility/interaction settings, item/block data, initial transform, translation/scale/rotation order, interpolation settings, per-tick updates, lifetime, audience, and removal path. Distinguish server entities from packet-only/client-side effects. For particles and beams, trace point generation, step size, iteration bounds, color/size transition, world and viewer selection, and task cancellation.

Explain the visual sequence in time order: initiation, geometry, animation curve, gameplay interaction, termination and resource cleanup. Estimate cost using actual update frequency, active entity/particle count and number of viewers. Flag unbounded tasks, repeated allocations, missing cancellation and orphaned display entities. State which details are inferred from decompiled output and corroborate critical branches with bytecode where useful.

When advising an original implementation, describe a fresh design and cite the observed reference locations. Do not copy private assets or large blocks of source without permission.
