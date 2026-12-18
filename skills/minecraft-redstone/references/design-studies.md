# Existing design studies

Studied 2026-12-18. Sources and limits are explicit so later agents can continue from real evidence. None of these is labeled user-verified in Java 1.21.11.

## Cubicmetre OSC Mark 6 controller — source-inspected

Primary sources: [creator repository](https://github.com/cubicmetre/osc-fire-control), [controller application](https://osc-fire-control.cubicmetre.net/), [original Mk.6 presentation](https://www.youtube.com/watch?v=q78LRgHt_zU). Video page/title and indexed description were consulted; the complete video was not watched and its world/schematics were not inspected.

Controller commit inspected: `ebbdea909bd17621ff43e9dd229bdd942c3c5d32`.

Actual files read: `src/types.ts`, `src/utils/calculations.ts`, `src/utils/validation.ts`, `src/components/NetherCalculator.tsx`, and repository README. The code is GPL-3.0; this skill does not bundle/reimplement it or distribute its assets.

### What the source establishes

- The application distinguishes `osc-mk6`, `osc-ms` and `osc-sfc`. They are not cosmetic labels. The main calculator applies variant-dependent origin offsets and vertical corrections; changing variant without changing the machine gives a different solution.
- Mk6/MS validation requires origin X, Y **and** Z divisible by 16; the SFC branch does not apply that rule. This is a particular controller contract, not a universal law for cannons or portals.
- Mk6/MS calculations use separate positive/negative horizontal calibration constants, vertical/horizontal coupling, coarse/fine counts, payload mode and magazine offset. A straight-line distance alone is insufficient input.
- `generateBinaryGrid` encodes settings into a 5×13 control grid, including passcode, signs, payload and mode. Rearranging displayed bits changes the machine instruction; a screenshot of a grid is not enough to derive the encoding.
- Validation checks horizontal target distance, allowed passcodes, payload bounds and count ranges. The present implementation rejects an XZ distance below 64 blocks; this is a controller-specific accepted-input constraint, not a general TNT minimum range.
- SFC instead uses signed orange/blue channel values derived from relative X/Z, 15-bit magnitude handling and a different allowed payload-size set. It must not receive the Mk6/MS grid protocol.
- The app's Overworld-to-Nether conversion floors X/Z divided by eight and preserves Y. That supplies a coordinate estimate, not a guarantee of which physical portal links.
- Time estimates are computed for the selected mode/variant using assumed 20 TPS. They are estimates from the controller, not observations of a server completing a launch.

### Engineering lessons

Preserve the full versioned assembly: schematic, origin, loader, panel, passcode and controller. Verify that a user's “Mk6.1” download actually corresponds to the controller branch being selected. Read range errors instead of clipping controls to plausible-looking values. Compare impact residuals by sign and axis because symmetry is not guaranteed by the calibration.

The code contains modeling assumptions and clamping/rounding. Successful validation proves only that its input checks passed; it does not certify a shot or perfect landing coordinates. Any adaptation needs measurements in the actual 1.21.11 environment.

## Orbital railcannon and older OSC revisions — creator-reported warnings

[Cubicmetre's indexed channel descriptions](https://www.youtube.com/channel/UCsrxrOtjmWnH5FJhJnkTRBg) direct users toward the updated Mk.6.1 download and report older compatibility problems: Mk5 affected by 1.21.3 honey-block slowdown changes, and the orbital railcannon affected by 1.21.5 entity-motion changes. Preserve those as scoped creator reports; they are not a claim that every cannon breaks, or that Mk6.1 has been tested here on 1.21.11.

Learn the transferable architecture: entity alignment, repeatable acceleration, staged control, target calculation and loading. Do not transfer the old arrow alignment or charge schedule into a new version merely because the mechanism looks similar. For an exact railcannon build, obtain the creator's actual revision/artifact and compare the changed subsystem before specifying blocks.

## Cubicmetre anti-air cannon — negative compatibility example

[The Best Air Defence in Minecraft is Finally Here!](https://www.youtube.com/watch?v=Q_MkxSD33Vw) has an indexed creator description warning that its schematic is highly directional and should not be rotated; it also reports that the cannon no longer works in 1.21.11+. This is metadata/description evidence, not an inspected schematic or a reproduced failure.

Do not offer it as a ready-to-build 1.21.11 air-defense solution. A repair study would need the exact schematic, the previous supported version and a first-divergence trace in the changed motion/control mechanism.

## Flying-machine control examples — creator-description study

See the two [ilmango references](flying-machines.md#existing-study-routes): observer-based engine fundamentals and minecart-position-controlled direction selection. They demonstrate distinct engine/control approaches, but the old video descriptions do not establish current compatibility or a complete placed-block plan.

## Mirrors and apparent evidence

Reuploads such as [Reden's OSC listing](https://redenmc.com/litematica/orbital_strike_cannon114514) and [Planet Minecraft's Mk6.1 listing](https://www.planetminecraft.com/project/cubicmetre-orbital-strike-cannon-osc-mk-6-1) can help locate a missing artifact, but uploader version tags do not prove creator testing. Verify origin, revision and rights before using/distributing assets. Do not run a downloaded BAT or macro-enabled workbook just to calculate coordinates; prefer inspected creator tools.

## Adding a design study

Record:

```text
Design / creator / revision:
Primary URL / access date:
Artifact filename, SHA-256 and license, if obtained:
Inspected material (source, description, transcript, frames, schematic, world):
Claimed game/server version and actual test environment:
Block origin, compass direction, chunk/section alignment:
Subsystems: input, memory, timing, alignment, actuator, loading, reset:
Exact input/output protocol and supported limits:
Mechanics demonstrated and evidence for each:
Failure modes and version boundaries:
Observed tests versus proposed tests:
What remains unknown / next smallest useful check:
```

Add concrete lessons, not a link pile. A title-only discovery remains a study lead; a source inspection remains source evidence until in-game behavior is observed.
