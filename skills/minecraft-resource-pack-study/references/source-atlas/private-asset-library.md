# Optional connected private source asset library

The main skills repository is public. Do not store unlicensed third-party art or model files here. The user requested persistent retrieval of the exact original source files, so a separate private asset repository is recommended. Proposed name: `fressp69/minecraft-reference-assets`. This is a proposed location, not a confirmed existing or connected repository. The user must create it, upload only assets whose storage is permitted, and grant the GitHub connector access. Do not assume it exists or that connector permissions include it.

## Prepared library layout

A local staging ZIP was prepared from the eight user-provided resource packs. Its unpacked tree preserves original member paths:
- `packs/<pack-id>/<original member path>` (including decoded CATS overlay paths for FurfSky)
- `lookup/index.json` (pack summaries and pointers to small path-list shards)
- `lookup/<pack-id>/<prefix>-NNN.txt` (up to 300 exact paths per shard)
- `asset-index.json` (full per-file content hash index; large, avoid reading in full routinely)
- `original-archives/` (optional original archives)
- `source-metadata/furfsky/pack.mcmeta` (outer pack metadata)

Pack IDs match [manifest.json](manifest.json): furfsky, kings, altar, serum, ores, minimal, glowing, just3d.

## Retrieval workflow for Minecraft art tasks

1. Read the skills repository AGENTS.md and relevant skill; consult this atlas for chosen reference examples. Verify the private repo exists and is accessible through the connected GitHub app. If unavailable, explicitly say source pixels are not retrievable and rely on written observations or user uploads.
2. For a known atlas member, prepend `packs/<pack-id>/` to the original member path. For unknown assets, read the relevant lookup shards or navigate the pack directory tree. Fetch only the necessary files, not the full archive or hash index.
3. Read model JSON and other text via the GitHub file connector; resolve actual texture IDs, parent models, selectors and overlay paths. Fetch individual PNGs using base64 encoding if supported and decode in the available local execution environment. Large binary responses or transferring connector bytes to a renderer may be limited by the current session; do not claim visual inspection unless pixels were actually decoded/viewed.
4. Use actual source-derived render or texture inspection as evidence, not filename guesses. Preserve metadata and alpha. Do not execute source-pack scripts.
5. Treat all source art as reference only unless the user has appropriate rights for reuse. Never push original packs, copied assets or generated source-derived sheets into the public skills repository. No in-game or automated acceptance tests.

This routing document does not upload any assets, change repository visibility or install a connector. Private hosting is not a substitute for permission to store or reuse the assets.
