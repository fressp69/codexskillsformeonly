# Exact schematic research and evidence

Inspected 2026-12-18, Java 1.21.11. This update moves two design studies from inaccessible listings to **actual downloaded and decoded artifacts**. It does not upgrade them to assistant-run in-game tests.

## Retrieved through normal creator downloads

| Artifact | Exact source | File facts | Evidence |
|---|---|---|---|
| brockade Breeze bottle v2 | [Product 9813](https://abfielder.com/Products/ProductDetails.php?id=9813), [download row/file 9572](https://abfielder.com/Products/ProductDownloadThankYou.php?productId=9813&file=9572) | 654 bytes; v7/data 4671; 8×4×5, 21 non-air records | Explicit 1.21.11 report in [creator post](https://www.reddit.com/r/technicalminecraft/comments/1qr9c8o/catching_breeze_wind_charges_with_0tick_pistons/); exact blocks inspected; no saved mobs. |
| JSRohio Wolf Cannon 1.1 | [Product 10402](https://www.abfielder.com/Products/ProductDetails.php?id=10402), [download row/file 10774](https://www.abfielder.com/Products/ProductDownloadThankYou.php?productId=10402&file=10774) | 4,638 bytes; v7/data 4671; 26×11×29, 980 records | Publisher reports Fabric testing, no exact runtime version; internal artifact author differs from publisher; four owned armored wolves and five owned pearls observed. |

Hashes are in [the breeze plan](exact-breeze-bottle.md) and [wolf plan](exact-wolf-cannon.md). Files remain in the user's downloads/research workspace, not redistributed in the skills repository. Use the creator's own downloads and the exact hash; page previews/counts can refer to older revisions. Browser downloads worked after ordinary HTTP clients received 403; no CAPTCHA, login, access restriction or payment was bypassed.

## Static extraction verification

The reusable `scripts/inspect_litematic.py` reads compressed NBT, signed region extents, continuous packed block indices, block states, selected inventory facts and sanitized entity positions. It generates complete local coordinate/layer reports while omitting ownership identifiers. Separate tests cover cross-long bit packing and negative-size inclusive minima. A review independently decoded the packed arrays using a different whole-integer approach and matched all 21/980 block records and the known metadata totals.

Both inspected regions have minimum `(0,0,0)` despite negative Y/Z sizes. Blocks/tiles and entity positions have different coordinate conventions. These two artifacts alone do not validate every possible multi-region/nonzero-minimum tile convention; inspect format behavior before relying on a new case. No offline parser output is a redstone simulation or proof of runtime functionality.

The wolf's raw saved entities have health 40 and wolf armor as well as foreign ownership. Sanitized JSON records ownership presence/sitting but does not fully dump arbitrary entity data; consult the build guide and raw artifact for commissioning rather than assuming JSON contains every mob setting.

## Additional mapped code read for alignment

Using the same checksum-verified official 1.21.11 server as [the earlier study](vanilla-code-study.md), selected classes were decompiled offline with CFR 0.152:

- `net.minecraft.world.entity.monster.breeze.Breeze` (`dal`), `getFiringYPosition`: source Y + half bounding-body height + 0.3.
- `net.minecraft.world.entity.monster.breeze.Shoot` (`dap`), `tick`: vertical aim uses target `getY(0.3)` for a standing target versus `getY(0.8)` for a passenger, relative to the source firing position. Horizontal vector uses target/source X/Z. This explains why target containment and rider status affect capture alignment.
- `AbstractMinecart` (`dgi`), passenger-attachment path was inspected, but no complete numeric minecart/breeze seating derivation was certified. The proposed target commissioning position is not an exported entity from the schematic.

Unresolved dependencies/decompiler limitations remain as described in the original implementation study. No target classes were executed.

## Rejected evidence shortcut

[Shulkr wolf listing](https://www.shulkr.com/en/schematics/X5CYLapDCXZE/orbital-wolf-cannon) labels a different 403-record selection as saved in 1.21.11, but its ordinary downloadable normalized build payload reports `mcVersion=1.21.7`. The page also calls the mechanism a TNT barrage. It is not used as the exact 1.1 build or as a runtime certificate. This mismatch illustrates why source bytes, revisions and preserved state matter more than promotional text.

## Remaining runtime evidence

For breeze: complete added mob cage, cart/source/target alignment, resting engine initialization, extreme shot spread, bounded storage and any release system.

For wolf: stable controller arming, deliberate local sign-floor release, actual owned pearls, potions, distant trigger under real tickets/server settings, restoration and restart. Exact source blocks, inventories and candidate chunk alignment now exist; these user-run checks still determine whether the complete assembled machine works in the intended environment.
