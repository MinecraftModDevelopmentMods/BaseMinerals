# Base Minerals

Base Minerals adds lithium, niter, phosphorus, potash, salt, saltpeter, sulfur
and silicon. The seven ores use KiriCattus's overlays. OreSpawn handles
placement, including the saved rules and shared ore sources.

This release is for Minecraft 1.16.5 and Forge 36.2.34. Install [OreSpawn 4.1.7.116051](https://github.com/MinecraftModDevelopmentMods/OreSpawn/releases/tag/4.1.7.116051)
on the client and server.
[Base Metals 3.1.2.116051](https://github.com/MinecraftModDevelopmentMods/BaseMetals/releases/tag/3.1.2.116051)
is optional in new worlds and supplies the Crack Hammer. Keep the matching
Base Metals installed when upgrading a world that contains its blocks or items.

Base Minerals shares its ore crushing recipes with Base Metals when installed.
[Modern Metals 3.0.0.116051](https://github.com/MinecraftModDevelopmentMods/ModernMetals/releases/tag/3.0.0.116051) supplies the shared crushing recipes when Base Metals is absent.

Mining lithium returns one ore block. Niter, phosphorus, potash, salt,
saltpeter and sulfur drop 2–4 powders, with Fortune increasing the upper
limit by its level. Silk Touch returns one ore block. A Crack Hammer gives
two powders per ore, as on the earlier branches.

Lithium and silicon smelting also works in the blast furnace, with the same
outputs and experience at half the cooking time. The old smith ingot trades
are available from level-two armorers, toolsmiths and weaponsmiths.

## Upgrading a world

Copy the whole save folder before opening it on 1.16.5, including level.dat
and serverconfig. Start the copy with Forge, Base Minerals, OreSpawn and the
1.16.5 versions of any other mods whose content it uses. Check existing blocks
and inventories, save, then reopen the copy.

Base Minerals reads the old Forge registry from the world and saves the
mineral ID mapping alongside it. Keep baseminerals-legacy-registry.dat with the
save because previously unloaded chunks may still use the old numeric IDs.
Placed molten lithium and silicon keep their fluid level. The old Forge filled
buckets become the matching named buckets.

See [building](docs/BUILDING.md), [ore generation](docs/ORE_GENERATION.md),
[upgrade checks](docs/WORLD_UPGRADES.md), [port decisions](docs/PORTING_116.md)
and [known limits](docs/KNOWN_ISSUES.md).
