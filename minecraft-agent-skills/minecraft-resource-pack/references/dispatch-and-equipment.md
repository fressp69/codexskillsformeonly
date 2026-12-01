# Item dispatch, visual states and custom equipment

Inspect assets/<namespace>/items/<id>.json separately from the model geometry under models/. Item definitions can select different models using supported display context, string selectors, range dispatch, conditions and empty branches. Follow the actual component and branch, not an assumed default. Keep inventory icon and held model separate where appropriate. Use exact version syntax and inspect existing pack conventions; do not mix legacy numeric model overrides and modern component selectors. A model selection tree represents appearance, not gameplay.

Custom equipment assets use a version-specific equipment definition and texture layer types. For supported Java 1.21.x versions inspect the equipment JSON, layers such as humanoid/wings, and matching textures/entity/equipment/<layer_type>/ assets; item equippable asset reference and server API must match the definition. Some textures use dyeable layer settings. Do not assume all wearable shapes can be customized with an equipment texture; real 3D rigging is separate. Use original asset names and the actual target version. Example schematic definition:
```json
{"layers":{"humanoid":[{"texture":"example:utility_suit"}],"wings":[{"texture":"example:utility_wings"}]}}
```
No server behavior is implied. The [source study](../../../skills/minecraft-resource-pack-study/references/four-pack-findings.md) records observed examples. User handles in-game verification.
