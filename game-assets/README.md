# Game assets

Detailed 3D props, each with its source recipe and its finished files.

- [`kit/`](kit): the production source. Start with [SETUP.md](kit/SETUP.md), then [GUIDE.md](kit/GUIDE.md). `kit/assets/<name>/` holds the model source, config and texture recipe of each asset.
- `assets/<name>/`: the GLB with 2K textures, FBX LOD0 to LOD2, previews, and `manifest.json`, which lists every output file with its size and SHA-256.

The 4K texture maps, Painter files and full size renders are not in this repository. They take about 200 MB per asset, which would soon outgrow it.

To add or update assets: `python3 game-assets/tools/publish.py <name> ...`

## Catalog

<!-- catalog:start -->
16 assets published.

| | Asset | Models |
|---|---|---|
| <img src="assets/arcade_cabinet/previews/hero.jpg" width="220"> | [Arcade cabinet](assets/arcade_cabinet/previews) | [GLB](assets/arcade_cabinet/SM_ArcadeCabinet.glb) · FBX [LOD0](assets/arcade_cabinet/SM_ArcadeCabinet_LOD0.fbx) · [LOD1](assets/arcade_cabinet/SM_ArcadeCabinet_LOD1.fbx) · [LOD2](assets/arcade_cabinet/SM_ArcadeCabinet_LOD2.fbx) |
| <img src="assets/cash_register/previews/hero.jpg" width="220"> | [Cash register](assets/cash_register/previews) | [GLB](assets/cash_register/SM_CashRegister.glb) · FBX [LOD0](assets/cash_register/SM_CashRegister_LOD0.fbx) · [LOD1](assets/cash_register/SM_CashRegister_LOD1.fbx) · [LOD2](assets/cash_register/SM_CashRegister_LOD2.fbx) |
| <img src="assets/chainsaw/previews/hero_0.jpg" width="220"> | [Chainsaw](assets/chainsaw/previews) | [GLB](assets/chainsaw/SM_Chainsaw.glb) · FBX [LOD0](assets/chainsaw/SM_Chainsaw_LOD0.fbx) · [LOD1](assets/chainsaw/SM_Chainsaw_LOD1.fbx) · [LOD2](assets/chainsaw/SM_Chainsaw_LOD2.fbx) |
| <img src="assets/electrical_panel/previews/hero_open.jpg" width="220"> | [Electrical panel](assets/electrical_panel/previews) | [GLB](assets/electrical_panel/SM_ElectricalPanel.glb) · FBX [LOD0](assets/electrical_panel/SM_ElectricalPanel_LOD0.fbx) · [LOD1](assets/electrical_panel/SM_ElectricalPanel_LOD1.fbx) · [LOD2](assets/electrical_panel/SM_ElectricalPanel_LOD2.fbx) |
| <img src="assets/espresso_machine/previews/hero.jpg" width="220"> | [Espresso machine](assets/espresso_machine/previews) | [GLB](assets/espresso_machine/SM_EspressoMachine.glb) · FBX [LOD0](assets/espresso_machine/SM_EspressoMachine_LOD0.fbx) · [LOD1](assets/espresso_machine/SM_EspressoMachine_LOD1.fbx) · [LOD2](assets/espresso_machine/SM_EspressoMachine_LOD2.fbx) |
| <img src="assets/fire_hydrant/previews/hero.jpg" width="220"> | [Fire hydrant](assets/fire_hydrant/previews) | [GLB](assets/fire_hydrant/SM_FireHydrant.glb) · FBX [LOD0](assets/fire_hydrant/SM_FireHydrant_LOD0.fbx) · [LOD1](assets/fire_hydrant/SM_FireHydrant_LOD1.fbx) · [LOD2](assets/fire_hydrant/SM_FireHydrant_LOD2.fbx) |
| <img src="assets/gas_cylinder/previews/hero.jpg" width="220"> | [Gas cylinder](assets/gas_cylinder/previews) | [GLB](assets/gas_cylinder/SM_GasCylinder.glb) · FBX [LOD0](assets/gas_cylinder/SM_GasCylinder_LOD0.fbx) · [LOD1](assets/gas_cylinder/SM_GasCylinder_LOD1.fbx) · [LOD2](assets/gas_cylinder/SM_GasCylinder_LOD2.fbx) |
| <img src="assets/generator/previews/hero.jpg" width="220"> | [Generator](assets/generator/previews) | [GLB](assets/generator/SM_Generator.glb) · FBX [LOD0](assets/generator/SM_Generator_LOD0.fbx) · [LOD1](assets/generator/SM_Generator_LOD1.fbx) · [LOD2](assets/generator/SM_Generator_LOD2.fbx) |
| <img src="assets/mailbox/previews/hero.jpg" width="220"> | [Mailbox](assets/mailbox/previews) | [GLB](assets/mailbox/SM_Mailbox.glb) · FBX [LOD0](assets/mailbox/SM_Mailbox_LOD0.fbx) · [LOD1](assets/mailbox/SM_Mailbox_LOD1.fbx) · [LOD2](assets/mailbox/SM_Mailbox_LOD2.fbx) |
| <img src="assets/oil_drum/previews/hero.jpg" width="220"> | [Oil drum](assets/oil_drum/previews) | [GLB](assets/oil_drum/SM_OilDrum.glb) · FBX [LOD0](assets/oil_drum/SM_OilDrum_LOD0.fbx) · [LOD1](assets/oil_drum/SM_OilDrum_LOD1.fbx) · [LOD2](assets/oil_drum/SM_OilDrum_LOD2.fbx) |
| <img src="assets/stove/previews/hero.jpg" width="220"> | [Stove](assets/stove/previews) | [GLB](assets/stove/SM_Stove.glb) · FBX [LOD0](assets/stove/SM_Stove_LOD0.fbx) · [LOD1](assets/stove/SM_Stove_LOD1.fbx) · [LOD2](assets/stove/SM_Stove_LOD2.fbx) |
| <img src="assets/traffic_light/previews/hero.jpg" width="220"> | [Traffic light](assets/traffic_light/previews) | [GLB](assets/traffic_light/SM_TrafficLight.glb) · FBX [LOD0](assets/traffic_light/SM_TrafficLight_LOD0.fbx) · [LOD1](assets/traffic_light/SM_TrafficLight_LOD1.fbx) · [LOD2](assets/traffic_light/SM_TrafficLight_LOD2.fbx) |
| <img src="assets/vending_machine/previews/hero.jpg" width="220"> | [Vending machine](assets/vending_machine/previews) | [GLB](assets/vending_machine/SM_VendingMachine.glb) · FBX [LOD0](assets/vending_machine/SM_VendingMachine_LOD0.fbx) · [LOD1](assets/vending_machine/SM_VendingMachine_LOD1.fbx) · [LOD2](assets/vending_machine/SM_VendingMachine_LOD2.fbx) |
| <img src="assets/walkie_talkie/previews/hero_back.jpg" width="220"> | [Walkie talkie](assets/walkie_talkie/previews) | [GLB](assets/walkie_talkie/SM_WalkieTalkie.glb) · FBX [LOD0](assets/walkie_talkie/SM_WalkieTalkie_LOD0.fbx) · [LOD1](assets/walkie_talkie/SM_WalkieTalkie_LOD1.fbx) · [LOD2](assets/walkie_talkie/SM_WalkieTalkie_LOD2.fbx) |
| <img src="assets/water_pump/previews/hero.jpg" width="220"> | [Water pump](assets/water_pump/previews) | [GLB](assets/water_pump/SM_WaterPump.glb) · FBX [LOD0](assets/water_pump/SM_WaterPump_LOD0.fbx) · [LOD1](assets/water_pump/SM_WaterPump_LOD1.fbx) · [LOD2](assets/water_pump/SM_WaterPump_LOD2.fbx) |
| <img src="assets/workbench/previews/hero.jpg" width="220"> | [Workbench](assets/workbench/previews) | [GLB](assets/workbench/SM_Workbench.glb) · FBX [LOD0](assets/workbench/SM_Workbench_LOD0.fbx) · [LOD1](assets/workbench/SM_Workbench_LOD1.fbx) · [LOD2](assets/workbench/SM_Workbench_LOD2.fbx) |
<!-- catalog:end -->

## Third party material

Scans and HDRIs in `kit/` come from [Poly Haven](https://polyhaven.com) (CC0). Fonts come from [Google Fonts](https://fonts.google.com) under their own open licences, mostly the SIL Open Font License. The font files carry their copyright and licence text, except Monoton, whose terms are on its [Google Fonts page](https://fonts.google.com/specimen/Monoton).
