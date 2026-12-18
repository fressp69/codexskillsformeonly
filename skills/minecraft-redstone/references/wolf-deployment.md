# Orbital wolf systems and remote controls

**Artifact follow-up:** revision 1.1/file 10774 has now been downloaded and decoded. Use [the exact build, chunk anchoring and setup guide](exact-wolf-cannon.md). The earlier failed retrieval below is retained as research history; [current evidence](exact-build-evidence.md) supersedes its artifact-availability limitation.

## Establish which mechanism the user means

The name can refer to a **vanilla pet-teleport deployment mechanism**, an actual entity launcher, a command/datapack imitation or a server mod. Do not assume wolf deployment needs TNT or wind-charge acceleration. A dramatic SMP clip does not establish vanilla behavior, unlimited range or server-side permissions.

The useful vanilla architecture is stock of owned tamed wolves → effects/conditioning if desired → controlled release from sitting → normal follow/teleport behavior. The remote trigger is an independent subsystem with different loading needs. This preserves existing wolves and their ownership; it does not summon a new pack from an item by itself.

## Target-version code findings

The supplied 1.21.11 code was inspected offline; see [provenance and mapped methods](vanilla-code-study.md).

- `Wolf.hurtServer` clears the ordered-to-sit flag after its initial invulnerability check, then delegates damage handling. Thus a controlled qualifying damage event can be a stand/release input. This does not establish that every damage source, armor state or invulnerability case works identically.
- `FollowOwnerGoal` checks ability to move/follow and periodically chooses movement or teleport behavior.
- `TamableAnimal.shouldTryTeleportToOwner` compares squared distance against 144. Teleport search tries nearby candidate positions and checks navigation/collision suitability; it is not an unconditional command teleport into the owner's exact block.
- Sitting/vehicle state and unsuitable destinations can prevent normal following/teleportation. Preserve ownership and verify the owner is available in the appropriate world; do not promise cross-dimension pet teleportation.

The [wolf reference](https://minecraft.wiki/w/Wolf) describes additional follow/teleport restrictions. Some of its detailed destination/grounding statements are marked for verification and need not exactly match the inspected target method. Prefer target-source checks for an exact deployment plan.

## Existing downloadable design study

[JSRohio's Orbital Wolf Cannon](https://www.abfielder.com/Products/ProductDetails.php?id=10402) lists revisions 1.0/1.1 and a Fabric-tested arrangement. Its published instructions describe tamed wolves, a chunk-corner plate, a specific sign/gravel support arrangement, optional dispenser potions, pearl chambers and departure through the Nether before reeling the rod. Those are **author instructions**, not reproduced tests. The description says “top left” while a later author comment says “top right”; neither is a compass coordinate. Do not resolve that contradiction by guessing. The actual artifact was unavailable (HTTP 403), so block placement, inventory and entity state were not inspected.

Transferable study: staging/conditioning, block-support release, pet AI and remote triggering can be combined. Unknown artifact details remain unknown; do not offer its listing as a certified 1.21.11 build or add a precise full-pack/potion claim.

## Fishing-rod remote is not automatically an infinite-range radio

The inspected `FishingHook.tick` calls `shouldStopFishing`: it requires a living owner with a fishing rod in either hand and squared distance no greater than 1024. `retrieve` also calls this check. A distant **normally ticking** bobber therefore fails the 32-block condition. The code does not give each vanilla rod its own independent persistent channel.

Technical remotes exploit the difference between a bobber that is entity ticking and a plate/controller in suitable processing states. Community [chunk-edge stasis analysis](https://www.reddit.com/r/Minecraft/comments/1navege) describes keeping the bobber outside entity processing while adjacent control remains usable, then removal/reeling causing the signal. This is a version-sensitive reported technique, not proof that a bobber in a completely unloaded chunk still processes a plate.

Design around actual chunk coordinates, not camera-relative corners. Map pearl ticket center/rings, portal tickets and player simulation on both sides of every edge. Loading the bobber too strongly can cause early expiry; loading the wolf stock too weakly prevents release/follow behavior. Other players or a portal can alter the carefully chosen states. Read [chunks](chunks.md) and [the pinned ticket record](vanilla-code-study.md).

Keep logout/restart/rod switching separate from deliberate reeling: deletion can look like the same falling-edge signal. Preserve the actual one-active-bobber-per-player behavior unless a verified different implementation is requested. The [Persistent Fishing Rods mod](https://modrinth.com/mod/persistent-fishing-rods) explicitly changes persistence/control; its feature list is not vanilla proof. Do not install it or replace the user's vanilla mechanism without that scope.

## Build and troubleshoot

First prove local release and teleport with **one owned wolf** at a suitable destination. Then add the selected conditioning/effect system, then the remote. Confirm wolves can leave vehicles/constraints if required. Verify the damage event with the actual wolf armor and health state; ongoing magma/fall/damage is not a harmless permanent staging condition.

Keep separate switches for arming, conditioning and release. Define trigger polarity so source loss does not accidentally look like deliberate deployment. Retain a manual local test/reset and accessible replenishment area. Scale only after stock crowding, destination space and server rules are checked; ordinary entity-cramming and collision do not disappear because the machine is called orbital.

| Symptom | Isolate |
|---|---|
| Pack stays sitting | No qualifying release event, wrong ownership, still constrained, protected/invulnerable state. |
| Stands but does not arrive | Wolf processing, follow/teleport eligibility, destination collision and dimension. |
| Triggers while travelling | Bobber enters entity ticking and fails distance; temporary portal/player tickets. |
| Triggers on login/restart | Remote lifetime loss versus intended edge; controller initialization. |
| Only works nearby | Missing remote/loading mechanism, not proof that pet teleport has that short range. |
| Stock loses health/armor | Conditioning/holding damage, crowding or unintended early release. |

For a complete build, obtain and inspect the exact revision; supply compass orientation, chunk-local placement, stocking/ownership, effect timings, arming/departure, activation and reset. Without that artifact, deliver a clearly labeled original design or explain the precise unavailable dependency, rather than promising the SMP video effect.
