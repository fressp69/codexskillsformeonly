# Upstream provenance

Source reviewed: user-supplied blockbench-mcp-project-main.zip, corresponding to https://github.com/jasonjgardner/blockbench-mcp-project (Apache License 2.0). See LICENSE here. The following scripts are retained from the upstream project through its GitHub raw main branch; the archive copies had matching byte lengths:
- blockbench-flipbook-textures/scripts/sheet_to_flipbook.py -> ../blockbench-animation-studio/scripts/sheet_to_flipbook.py
- blockbench-gpt-image-textures/scripts/resize_to_atlas.py -> ../blockbench-texture-architect/scripts/resize_to_atlas.py

The three architect/studio skill guides are newly written, condensed adaptations of upstream modeling, use, UV-scale, image texture, animation, flipbook, and vanilla-texture guidance for ordinary ChatGPT and vanilla Java. They change routing, dependencies, platform assumptions and delivery requirements. The offline cuboid renderer, demo generator, and direct .bbmodel UV extractor are new local implementations, not original upstream MCP tools. Live MCP configurations, paid API clients, Bedrock PBR, Hytale, and reviewer agents were intentionally excluded. Existing repository licenses are not replaced.
