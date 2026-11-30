# Base Minerals 1.16.5 upgrade checks

The older saves store a Forge registry snapshot alongside their numeric chunks.
Two saves may assign different numbers to the same mineral block. The upgrade
uses the registry in the save being opened, supplies named states only during
that chunk's flattening pass, and keeps the mapping for later reloads.
Ordinary mineral blocks have one state. The two molten blocks map the old
metadata nibble to the named level property. Existing item names carry forward,
and Forge's old universal buckets become named lithium and silicon buckets.

The packaged test runner copies the source world and fingerprints every file.
It checks every original chunk after conversion and reload. It compares exact
mineral coordinates and states, chest inventory slots, stack sizes, custom
names, unrelated NBT tags and the saved OreSpawn mineral rules. A test chest
and placed blocks extend coverage to every item and block in the source
registry. The fixture also covers all 16 fluid levels for each registered
molten block. Each original chunk must reach the flattened 1.16.5 format
(DataVersion 2586 or later). Already flattened 1.13.2, 1.14.4 and 1.15.2 saves are checked with
the separate named-world runner, including their inventories and saved rules.

The census reads each chunk using its own DataVersion. Vanilla's
BitStorageAlignFix at version 2527 changed palette entries to stop at long-word
boundaries. The test reader handles both formats, including mixed old/new chunks
during a normal first open; its synthetic fixtures cover five- through nine-bit
palettes on both sides of the transition.

    python tools/validation/port116/verify_upgrade.py --java <java8> --runtime <forge-server-runtime> --source <old-world> --output <new-run-directory> --mods <baseminerals.jar> <orespawn.jar> [basemetals.jar]

Use verify_named_upgrade.py with the same arguments for a 1.13.2, 1.14.4 or 1.15.2 source. It
does not insert the numeric fixture or alter the source world. Keep
baseminerals-legacy-registry.dat with any previously flattened save: chunks
that were never loaded may still need its original registry mapping.

The default probe chunk is (64, 64). Supply --probe-chunk X Z to use a different
generated chunk outside the spawn area. Add --natural-open to check a normal
first open before converting the remaining chunks. Use verify_census.py with
--seed and --probe to check new ores across all three vanilla dimensions.

Keep the original world and its mod set together. Forge and any companion mods
own conversion of their own blocks, items and saved data.

Forge 36 reports retired biome/profession registries and vanilla sign, dye,
zombie-pigman, sound and memory entries when opening older saves. Dedicated
servers can continue without a confirmation prompt. The disposable runner audits
those exact known vanilla lists even when there is no prompt, and rejects unknown
missing content. Complete warning lists remain in the qualification logs.
Do not use blanket confirmation on a player world; inspect its missing list.
