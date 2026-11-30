package zone.moddev.mc.baseminerals;

import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.fml.DeferredWorkQueue;
import net.minecraftforge.fml.DistExecutor;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.event.lifecycle.FMLCommonSetupEvent;
import net.minecraftforge.fml.event.lifecycle.InterModEnqueueEvent;
import net.minecraftforge.fml.javafmlmod.FMLJavaModLoadingContext;
import zone.moddev.mc.baseminerals.client.MineralFluidRenderer;
import zone.moddev.mc.baseminerals.loot.MineralPowderCount;
import net.minecraft.loot.LootFunctionType;
import net.minecraft.util.ResourceLocation;
import net.minecraft.util.registry.Registry;
import zone.moddev.mc.baseminerals.worldgen.BaseMineralsWorldgenProvider;

@Mod(BaseMinerals.MOD_ID)
public final class BaseMinerals {
    public static final String MOD_ID = "baseminerals";
    public static LootFunctionType MINERAL_POWDER_COUNT;

    public BaseMinerals() {
        DistExecutor.runWhenOn(Dist.CLIENT, () -> MineralFluidRenderer::register);
        FMLJavaModLoadingContext.get().getModEventBus().addListener(this::setup);
        FMLJavaModLoadingContext.get().getModEventBus().addListener(this::enqueueProvider);
    }

    private void setup(FMLCommonSetupEvent event) {
        event.enqueueWork(() -> {
            MINERAL_POWDER_COUNT = Registry.register(Registry.LOOT_FUNCTION_TYPE,
                    new ResourceLocation(MOD_ID, "mineral_powder_count"),
                    new LootFunctionType(new MineralPowderCount.Serializer()));
        });
    }

    private void enqueueProvider(InterModEnqueueEvent event) {
        BaseMineralsWorldgenProvider.enqueue();
    }
}
