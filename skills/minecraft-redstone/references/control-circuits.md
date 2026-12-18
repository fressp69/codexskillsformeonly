# Logic, state and sequencers

This is a selection and design method. The functional contracts below are original engineering guidance; a truth table alone is not a placed-block circuit. Use [worked fixtures](worked-fixtures.md) for exact small layouts and [the circuit catalog](https://minecraft.wiki/w/Redstone_circuit) to obtain a specific Java implementation when compactness matters.

## Select the right state model

| Need | Useful model | Failure to prevent |
|---|---|---|
| Either input requests action | OR | Backfeeding one source into another; isolate branches. |
| All conditions required | AND | Treating arbitrary analog nonzero strengths as normalized Boolean values. |
| Active-low control | NOT | Torch latency and burnout under rapid feedback. |
| Inputs disagree | XOR | Unequal path delays causing transient pulses. |
| One-shot from an edge | Monostable | Triggering twice on press/release or losing a second request during recovery. |
| Remember on/off | T flip-flop | Double edges toggling back to the initial state. Bulb+comparator is a simple baseline. |
| Separate set/reset | RS latch | Simultaneous asserted inputs; define priority or prohibit the state explicitly. |
| Capture data when enabled | D latch/register | Data and enable changing in the same update window. |
| Fire every N events | Counter | Carry/ripple delay, overflow and missing reset. |
| Ordered multi-step action | Sequencer/state machine | Reentry into a moving mechanism; add busy/ready and reset states. |

Do not merge Boolean conditions directly into analog wiring unless the threshold behavior is intentional. Normalize signals where it makes the interface easier to reason about. A comparator's two modes provide compare/subtract, not all logic gates automatically.

## Clocks

Choose a clock by period, output width, stop semantics and reload behavior. A repeater loop is a circulating pulse; initializing it incorrectly can latch the loop on. Two observers can make a fast oscillator but may overwhelm downstream devices. Comparator feedback clocks depend on the exact feedback geometry; do not assign a universal period. Hopper clocks trade size for item-based delay and visible state. Pulsing a dispenser faster than its response window does not imply one operation per edge.

If stopping immediately would strand a door or ejector mid-cycle, gate **new requests** and let the current cycle complete. If the user needs emergency stop, explain how recovery differs from ordinary disable. Separate normal enable, input trigger, busy, completed and fault indications.

## Sequencing method

Write a transition table before choosing compact circuitry:

| State | Accepted input | Outputs | Exit condition |
|---|---|---|---|
| Idle | New request | Ready on | Request latched |
| Prepare | Reset/abort as designed | Inhibit new requests, align/load | Alignment complete |
| Actuate | No ordinary retrigger | Execute staged movement | Last stage complete |
| Recover | No ordinary retrigger | Return actuators, clear temporary state | All home conditions met |
| Fault | Explicit recovery | Keep further launches inhibited | Known reset state |

Translate each condition into actual sensors or a documented delay assumption. A timer is not a position sensor. If a mechanism cannot observe an obstruction, state that its controller assumes a clear path.

For counters and decoders, define bit order, sign encoding, valid input range and reset. Never silently clip an out-of-range target into a plausible but wrong actuator setting. See [the inspected cannon controller](design-studies.md) for why variant-specific encoding matters.

## Other mechanism families

The same interfaces apply to combination locks, combination displays, elevators, bridges, item elevators, water/lava gates, musical sequencers, game boards, redstone computers, railway stations and automatic farms. Choose a family-specific reference before producing exact builds. For computers, specify word width, instruction/data storage, clocking and I/O; for music, distinguish musical timing from server lag; for traps, specify sensor eligibility and reset. These are extension routes, not claims that one circuit fits all families.
