# Minecraft 1.16.5 port

The source is the local 1.15.2 candidate, including the seven mineral overlays,
additive hammer tags and saved-world conversion. Its source manifest is sealed
with the local qualification receipt. The 1.15 work remains uncommitted; the Git
ancestor is released 1.14.4 e30ddcb.

The target is Base Minerals 2.5.2.116051, Minecraft 1.16.5, Forge 36.2.34 and
official 1.16.5 mappings (MCP config 20210115.111550). Gradle 9.6.1, ForgeGradle
7.0.34, Renamer 1.1.5 and Foojay 1.0.0 remain. Gradle uses Java 17, Mavenizer
uses Java 25, and compilation/Minecraft use Java 8. Resource pack format is 6;
the vanilla target DataVersion is 2586.

## Decisions

- Keep all 17 block, 41 item and four fluid IDs, recipes, tags, names, properties
  and bucket identities. The seven ore defaults, material IDs, stable legacy
  rule IDs and standard placement channel are unchanged. There is no second
  generator, terrain replacement, retrogen or new equipment.
- Use 1.16's native loot function type registry while retaining the earlier
  uniform 2..4+Fortune powder formula. Lithium and Silk Touch return one ore.
  Keep the shared crushing serializer and both companion hammer tags. Mark
  mineral blocks as requiring the correct tool under the new block properties.
- Keep client render-layer registration, ore cutouts, molten-fluid translucency,
  fluid attributes, bucket tinting and native flow/heat behaviour. Base Minerals
  has no doors, trapdoors or bars to carry forward from the companion cutout fix.
- Capture the world registry before SaveFormat's new codec-based level reader
  removes or converts legacy data. Wrap its compressed level reads, cache the
  mapping by canonical save directory, and write the sidecar when chunks need
  it. Listing a save must not write a new sidecar. Read dedicated player data
  through PlayerData, and capture the three-argument ChunkLoader constructor's
  directory. Keep conversion scoped to that chunk's original numeric mapping.
- Leave the new dynamic biome/dimension registries and BiomeLoadingEvent to
  OreSpawn. The add-on still submits one typed ore-only provider through the
  supported public API during InterModEnqueueEvent. Use the existing dimension
  selector for ordinary dimensions and Nether/End exclusion.
- The build uses OreSpawn 4.1.7.116051 with optional Base Metals 3.1.2.116051 and Modern Metals 3.0.0.116051.
- The older material settings/screens and Tinkers integration remain unported.
  Keep registered content for existing saves and use OreSpawn generation controls.

References: [Forge 1.16 porting documentation](https://docs.minecraftforge.net/en/1.16.x/legacy/porting/),
the [linked 1.15–1.16 primer](https://gist.github.com/50ap5ud5/f4e70f0e8faeddcfde6b4b1df70f83b8),
[Minecraft 1.16.5 release notes](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-16-5),
the exact mapped Forge 36.2.34 classes, OreSpawn's local public API/provider
documentation, and its sealed 4.1.7.116051 qualification receipt.

The local handoff records the actual tested hashes and results. A successful
local port does not imply manual gameplay acceptance or published dependencies.
