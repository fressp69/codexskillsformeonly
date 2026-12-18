# Easy Java iron farms

## Mechanics to preserve

A panic-based Java design can use three eligible villagers; gossip-based summoning needs more participants. Villagers need recent sleep, no recently detected golem and no recent nearby successful summoning, plus a valid spawn position. Continuous fear that prevents sleep can stop a farm later even if it worked initially. Nearby golems can suppress further attempts. Java panic farms do not inherit Bedrock's workstation/village-count recipes. [Iron-golem summoning](https://minecraft.wiki/w/Iron_Golem), [Java farming](https://minecraft.wiki/w/Tutorial:Iron_golem_farming)

Design the villager bed access, controlled hostile line of sight, spawn surface, golem transport, kill/removal and item collection as separate functions. This is not natural hostile-mob spawning: the presence of a zombie is the scare input, not an iron-golem mob-cap slot. Proper entity-ticking coverage can support remote operation without a nearby player; world spawn alone does not provide it in 1.21.11.

## Existing low-material design study

Creator: **ianxofour**, [Iron Farm on Day 1 of Survival](https://www.youtube.com/watch?v=-oYyJ6jfSPU); [archived description and FAQ](https://preservetube.com/watch?v=-oYyJ6jfSPU). Description/FAQ studied; video frames and schematic not reconstructed here.

The original prioritizes early survival: no preexisting iron, lava or name tag required, with a lava upgrade available. The creator's historical rates differ by setup/version; they are not measured 1.21.11 output. The FAQ identifies practical failure causes: a zombie failing to board because the approach is at the wrong level; an off-center boat permitting golem spawns in the chamber; golems hidden in caves; and spawn surfaces outside the pool. It explicitly warns against substituting a bamboo raft. Preserve the author's current corrections rather than following an old reupload unchanged.

Transferable lesson: transport and spawn control are the difficult parts, even when redstone/material cost is low. Adding beds, a workbench or more villagers is not a universal repair. Acquire the exact build instructions before delivering this as a coordinate-complete farm.

## Choosing and placing the farm

For a first farm use one supported small module near available villagers. Decide whether terrain excavation or an elevated spawn-proof platform is easier **at the actual site**. Underground designs save materials but need scrutiny for hidden valid spawn positions. Elevated designs cost blocks and transport work but make the spawn volume easier to inspect.

Map the villagers, all plausible spawn surfaces and nearby golems in three dimensions. Include caves, village structures, temporary construction blocks and the transport route. A horizontal circle drawn at ground level is not sufficient. Keep independently replicated modules out of one another's detection/summoning influence using the selected design's spacing; do not claim a universal distance measured only between platforms.

Keep the scare mob contained, persistent as required by that design and protected from sunlight or golems. Verify a real seated zombie rather than assuming a boat nearby means it boarded. Use appropriate safe access for villager loading and bed repair. Do not let testing on Peaceful erase a required hostile mob.

## Troubleshooting in useful order

1. **Did eligible villagers actually sleep?** Check bed access/claiming and whether fear is interrupted at the right time; observe the selected design's cycle.
2. **Is a golem already nearby?** Inspect the kill chamber, cave pockets and surrounding terrain. Move/remove the specific interfering golem rather than globally deleting entities.
3. **Is the spawn volume valid?** Check headroom, support and spawn-proofing for the actual generator positions. Do not substitute arbitrary transparent blocks and assume all properties match.
4. **Is the scare mob present and correctly positioned?** A dead zombie is not necessarily a despawn bug; a golem may have spawned beside it.
5. **Does the process stop only when leaving?** Overlay entity-ticking coverage across villagers, hostile mob, golem path and items. The old fixed-spawn-chunk advice is obsolete.
6. **Are ingots produced but missing?** Trace kill speed, hopper direction, overflow, item destruction and counting interval.

For the user's acceptance check include initial daytime setup, at least one night/sleep opportunity, repeated summoning/removal, departure with a loader, and normal restart. Record collected ingots and elapsed time separately from theoretical spawning attempts.
