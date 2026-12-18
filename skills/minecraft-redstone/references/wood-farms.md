# Logs, tree plots and automated harvesting

## Start with the wood requirement

If the user needs a named log, preserve that species requirement. If they need planks, sticks or generic fuel, compare a bamboo farm or manual plot before recommending a large TNT tree factory. Bamboo crafting products do not replace every log-dependent recipe.

For low setup effort, a spaced manual birch/oak plot or a 2×2 spruce growing area is often a better first step than transporting a blast chamber's parts. Birch avoids oak's branching variants; large spruce can provide substantial manual harvests but needs vertical access and four saplings per planting. Decide light, spacing, ceiling control and collection around the chosen species. [Tree farming](https://minecraft.wiki/w/Tutorial:Tree_farming)

Do not generalize one species' growth mask to acacia, dark oak, jungle, cherry, mangrove, pale oak, azalea or Nether fungi. Growth clearance, substrate, branching and replanting differ. A build titled universal may support only a listed subset or require mode changes.

## Automation layers

1. **Planting:** many overworld sapling farms still require the player placing saplings. A dispenser with saplings is not a vanilla sapling-planting machine.
2. **Growth:** random growth or bone meal; verify light, substrate and clearance. Bone meal consumed does not guarantee a successful tree every attempt.
3. **Detection/routing:** identify successful growth before pushing; control branch/leaf obstruction and block backlog.
4. **Harvest:** player axe, a verified TNT chamber or a suitable more complex breaker. Pistons can route blocks but do not automatically drop logs as items.
5. **Collection/replenishment:** separate logs, saplings, sticks/apples and other byproducts; retain planting reserve before composting leftovers.

Huge fungi use fungus/nylium and bone-meal mechanics, not the overworld sapling recipe. Dedicated systems can automate different portions of that loop. A moss/azalea or fungus-specific build does not prove an arbitrary sapling farm can replant itself unattended.

## Existing design study

Creator: **ianxofour**, [Versatile Tree Farm](https://www.youtube.com/watch?v=6xe4I4EqnFw). Indexed description identifies modes for overworld trees, Nether growth and huge mushrooms; current title includes cherry. Do not infer support for every newer tree from that wording. The machinery uses modes and a TNT-harvesting arrangement; obtain its current corrections and exact layout before reproducing it.

An independently published [self-sustaining upgrade by Huge Fungi Huggers](https://www.planetminecraft.com/project/simple-universal-amp-nether-tree-farm-ianxo4-rates-amp-self-sustaining-upgrade) adds sorting/composting and collection changes. Treat its claimed positive bone-meal balance as a particular upgrade/mode claim, not a property of the original or every species. An [Alternate Current issue](https://github.com/SpaceWalkerRS/alternate-current/issues/23) documents a duper/update-order incompatibility; an [alternate duper adaptation](https://www.youtube.com/watch?v=povFs7-MjLQ) is a separate design to inspect, not permission to move arbitrary TNT components.

Evidence here is text/metadata/issue study; no world, schematic or video-frame reconstruction was performed. Source rates, mode claims and modified variants are not personally verified 1.21.11 results.

## Sustaining the farm

Measure a batch with recorded starting saplings/fungi and bone meal. After accounting for planted stock, spills and retained reserve, determine whether the loop is positive. Large output is irrelevant if planting stock drains away. A composter attached to the output does not automatically make a design bone-meal positive.

Route logs away from explosions and preserve leaves/byproducts required for replacement stock. Avoid unrestricted overflow that destroys saplings before the user notices. Include output-full behavior, growth failure detection, TNT stop/start and safe access to remove one malformed tree.

For player-assisted use specify the planting position/aim, tool/input requirements, offhand items if relevant and how the user stops. Do not install an autoclicker or call a macro-dependent workflow fully automatic vanilla redstone.

## Troubleshooting

| Symptom | First checks |
|---|---|
| Bone meal used but no growth | Correct substrate, species pattern, light/clearance, wrong selected mode. |
| Bottom log remains | Actual blast height, growth position and mode before changing TNT power. |
| Works for one tree, not another | Species-specific mask/branching, mode switches and latest supported list. |
| Saplings run out | Leaf recovery, planting reserve, compost routing and explosion/item losses. |
| Duper fails after optimization | Exact redstone implementation and the matched adaptation. |
| Stops without player | Planting input, loader coverage and growth requirements as separate causes. |

User checks: small batch for each supported mode, stock balance, collection, malformed-growth recovery, ordinary stop/start and interrupted loading. Verify a mode before running an expensive reserve dry.
