# Known limits for Minecraft 1.16.5

The 1.12 material and molten-form switches in BaseMinerals.cfg and their settings
screens have not been ported. The registries keep the old content available
for saved blocks and inventories. Use OreSpawn to change ore generation.
The 1.12 Tinkers' Construct integration does not carry over to Forge 36.

OreSpawn 4.1.7.116051 writes empty dimensions or dimension_selectors objects
for some vanilla and companion-mod rules. Its bundled JSON schema rejects
those empty objects, although the engine loads and runs them. The Base Minerals
rules validate against that schema. This needs an OreSpawn serialization/schema
correction before claiming full saved-profile schema validation; the local
receipt retains the failures.

Older saves also log Forge/vanilla registry and entity-attribute changes, including
the retired biome registry, zombie-pigman names and the old Forge swim-speed,
name-tag-distance and entity-gravity attributes. The automated upgrade checks
verify Base Minerals blocks, fluid levels, stacks and rules; they do not promise
lossless conversion of every other mod's entities or attributes.

OreSpawn 1 settings need to be imported on a supported older installation before
moving the world. Carry the resulting saved profile with the world.

An already-converted world whose numeric registry or original chunks were
discarded requires the original backup for lossless conversion.
