# State models and visual effects

Resource packs may use multiple static model JSONs for a sequence of poses, an animated texture strip on a static surface, or both. Determine which motion needs actual changing silhouette and which can be painted. Read source item definition selectors and .png.mcmeta independently. Static model states are useful for server-controlled pose/timing; texture strips generally share client animation clocks and are not authoritative per-action state.

Keep fixed pivot, UV grid, base silhouette and approved pixels across frames. Choose frame count and tick cadence to explain motion rather than increasing frames indiscriminately. Use alpha-cutout flat planes for thin rings, glyphs, waves or decorative effects when suitable; keep real thickness for required volumetric appearance. Partial alpha and shader effects may not be represented by the offline renderer. Use the existing converter and APNG preview for actual texture strips and the model renderer for static model states. No live game checks.

See [source study](../../minecraft-resource-pack-study/references/four-pack-findings.md) and [Paper display FX](../../../paper-display-fx/SKILL.md) for runtime visual state ownership.
