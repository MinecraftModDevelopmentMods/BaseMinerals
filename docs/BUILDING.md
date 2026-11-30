# Building the 1.16.5 candidate

Use the nested Base Minerals 116/BaseMinerals project. The wrapper pins Gradle
9.6.1 with ForgeGradle 7.0.34, Renamer 1.1.5 and Foojay 1.0.0. Use Java 17 for
Gradle, Java 25 for Mavenizer and Java 8 for compilation and Minecraft. Keep
Eclipse and command-line launches on the same physical Gradle cache. Do not run
two builds against that cache at once.

Stage the published OreSpawn, Base Metals and Modern Metals jars before building.
The stager checks the SHA-256 pins in gradle/dependencies.json.

    python gradle/stage-legacy-dependencies.py .gradle/legacy-dependencies

    ./gradlew check build javadoc verify116ReleaseArtifacts write116ReleaseChecksums
    ./gradlew genEclipseRuns eclipse

Pass the exact installed JDK paths with org.gradle.java.installations.paths
and disable toolchain auto-detection/downloads when reproducing qualification.
The local evidence directory retains the commands and toolchain paths used.

The generated Eclipse launches quote paths containing spaces and stage processed
production classes/resources together. The ordinary launch excludes executable
test probes. runClientWithBaseMetals.launch uses a separate directory with its
selected mapped companion jar. The other launches cover Modern Metals on its own and both metal mods together.

Local companion support pins both player and mapped jars. After rebuilding a
sibling, run pinLocalBaseMetals and regenerate Eclipse before using that profile.
The final handoff states whether the profile uses public or local companion bytes.
Build/test probes remain separate from the production mod and are never published.
