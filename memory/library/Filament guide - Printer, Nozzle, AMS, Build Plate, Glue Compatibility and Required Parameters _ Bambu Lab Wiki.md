Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki 

3/18/26, 8:30 AM 

󰋜 / general / filament-guide-material-table 

## Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters 

This article is a filament guide to help you choose the right filaments and materials with nozzle and plate compatibility, printing settings and storage info 

To ensure successful prints with Bambu Lab 3D printers, we have prepared recommendations for selecting the appropriate filaments based on different nozzles and build plates. Additionally, we provide printing and storage settings for various materials. 

## **Printer, Nozzle and AMS Compatibility** 

Refer to the table below to set up your printer parameters according to the type of filament and nozzle. 

**1. Printer. ABS, ASA, PC, PA, and their CF/GF reinforced materials, such as ABS-GF, PC-CF, PA-CF/GF, PA6-CF/GF, PAHT-CF/GF and other filaments need to be printed at higher heatbed temperature and chamber temperature to suppress model warping, shedding and ensure high enough interlayer (Z-bonding) strength, so when using them to print models, especially models with large size and high filling density, it is recommended to use a enclosed printer , such as Bambu X1, X1C, P1S, etc, and it is not recommended to use open-frame printers, such as unsealed Bambu P1P, Bambu A1 mini, Bambu A1, etc.** PLA, PETG, TPU, and their CF/GF reinforced materials, such as PLA-CF/GF, PETG-CF/GF and other filaments are not easy to warp during printing, so they can be printed with open - frame and enclosed printers. Among them, for PETG and PETG-CF/GF, in order to avoid the low ambient temperature causing the low interlayer strength of the model, it is more recommended to use a enclosed printer. 

**2. Nozzle. When printing carbon fiber or glass fiber-reinforced materials or particles infilled materials, like PLACF/GF, PETG-CF/GF, ABS-CF/GF, PA-CF/GF, PAHT-CF/GF, PET-CF/GF, PLA Marble, PLA Sparkle, PLA Glow and so on** , **do not use a 0.2 mm nozzle** , otherwise the probability of clogging will be very high; **and not recommended using a stainless steel or brass nozzle** whose hardness is not high enough, otherwise the nozzle will be worn obviously soon. When the diameter is increased from 0.4 mm to 0.6 mm and then to 0.8 mm, the printing fineness decreases, but the clogging probability also decreases in order. So, the **0.6 mm nozzle is recommended as the first choice for these materials, and the 0.4 mm nozzle is the second choice (the recommended layer height is between 0.15 and 0.3 mm, and lower speeds are recommended)** .  However, **as for some specially designed Bambu filaments, such as Bambu PLA-CF, Bambu PETG-CF, Bambu PLA Marble, Bambu PLA Sparkle, Bambu PLA Glow, and etc** . **, the 0.4 mm nozzle is still highly recommended as the first choice to obtain better qualities.** 

Before using these materials, it is recommended to set the nozzle temperature to 280 °C, and then use an Allen key and a needle to clean the inside to reduce the risk of clogging during the printing process. Do the same if the nozzle gets clogged during printing, and ensure the inside is clean before the next printing. If the nozzle is clogged, please refer to Nozzle clogs | Bambu Lab Wiki to clean it. 

**3. AMS & AMS lite. Please note that AMS and AMS lite do not support too soft, too brittle, or too hard and rough filaments.** Too soft filaments include TPU 95A, TPU 85A, TPU 83A, TPU 80A, **damp PVA or BVOH** , etc., which are difficult to pass through the AMS / AMS lite channel and can easily cause loading and unloading failures, clogging, 

https://wiki.bambulab.com/en/general/filament-guide-material-table 

1/10 

3/18/26, 8:30 AM 

Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki 

and other issues. Some brands of PET-CF, PLA Wood, PA-CF/GF, PAHT-CF/GF, and other filaments are too brittle and prone to break in the AMS / AMS lite channel. Some brands of PET-CF, PA-CF/GF, PAHT-CF/GF, PLA-CF/GF, and other filaments are too hard and rough, which can easily damage the AMS / AMS lite channel. Besides,  AMS has transmission gear which can work together with the extruder gear to make sure some rough and / or soft filaments can be loaded and unloaded successfully despite the greater resistance, but the AMS lite does not, so some certain kinds of filaments like PLA Glow (Glow-in-the-dark), PETG-CF, PLA LW (low weight), PLA Wood and etc. can be compatible with AMS but may not be compatible with AMS lite. 

Note: Before using the engineering materials, the filament needs to be dried. - - - - Printing Tips for Engineering materials like ABS, ABS GF, ASA, PC, PA, PVA,TPU, PA CF/GF, PAHT CF, PET CF, PPA-CF, PPS-CF, etc. | Bambu Lab Wiki ， Filament Drying Recommendations | Bambu Lab Wiki 

⚠️ **Warning!** While a filament might load and unload smoothly at first, its physical texture plays a major role in the long-term health of your AMS inner PTFE tuber (which are replaceable). Rough or abrasive materials, such as carbon fiber or glow in the dark, can eventually grind down the internal PTFE feed channels. To avoid PTFE damage, you should always verify if a material is too abrasive for the AMS before committing to long-term use. 

||**Filament**|**Open-frame**<br>**printer**<br> **P1P**、**A1**、**A1**<br>**mini**、**etc**|**Enclosed**<br>**printer**<br>**X1**，**X1C**，<br>**X1E**，**P1S**、<br>**etc**|**0.2 mm**<br>**Nozzle**|**0.4 mm Nozzle**|**0.6 mm**<br>**Nozzle**|**0**|
|---|---|---|---|---|---|---|---|



https://wiki.bambulab.com/en/general/filament-guide-material-table 

2/10 

Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki 

3/18/26, 8:30 AM 

|||||||||
|---|---|---|---|---|---|---|---|
||**PLA***|Available|Available|Available|Available|Available|A|
||**Wood /**<br>**Rock /**<br>**Metal-flled**<br>**PLA**|Available|Available|Unavailable|Available|Available|A|
||**PLA-CF/GF**|Available|Available|Unavailable|**Bambu PLA-**<br>**CF**：<br>**Recommended**|Available|A|
||**PLA**<br>（**Glow-in-**<br>**the-dark**）|Available|Available|Unavailable|**Bambu PLA**<br>**Glow**：<br>**Recommended**|Available|A|
||**PVA**、<br>**BVOH**<br>（**Dry**）|Available|Available|Available|Available|Available|A|
||**Support**<br>**W**、<br>**Support for**<br>**PLA**、<br> **Support**<br>**for**<br>**PLA/PETG**|Available|Available|Available|Available|Available|A|
||**PETG**|Available|Available|Available|Available|Available|A|
||**PETG HF**|Available|Available|Available|Available|Available|A|
||**PETG**<br>**Translucent**|Available|Available|Unavailable|Available|Available|A|
|||||||||



https://wiki.bambulab.com/en/general/filament-guide-material-table 

3/10 

Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki 

3/18/26, 8:30 AM 

|||||||||
|---|---|---|---|---|---|---|---|
||**PETG-CF**|Available|Recommended|Unavailable|**Bambu PETG-**<br>**CF**：<br>**Recommended**|Available|A|
||**TPU**|Available|Available|Not<br>Recommended|Available|Available|A|
||**ABS**|Not<br>Recommended|Recommended|Available|Available|Available|A|
||**ABS-GF**|Not<br>Recommended|Recommended|Unavailable|Available|Available|A|
||**ASA**|Not<br>Recommended|Recommended|Available|Available|Available|A|
||**PC**|Not<br>Recommended|Recommended|Not<br>Recommended|Available|Available|A|
||**PA**|Not<br>Recommended|Recommended|Unavailable|Available|Available|A|
||**PA-CF/GF**<br>**PA6-CF/GF**<br>**PAHT-**<br>**CF/GF**|Not<br>Recommended|Recommended|Unavailable|Available|Recommended|A|
||**PET-CF/GF**|Not<br>Recommended|Recommended|Unavailable|Available|Recommended|A|
||**Support for**<br>**PA/PET**|Not<br>Recommended|Recommended|Unavailable|Available|Recommended|A|
|||||||||



https://wiki.bambulab.com/en/general/filament-guide-material-table 

4/10 

Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki 

3/18/26, 8:30 AM 

|**PPA-CF/GF**|Not<br>Recommended|Recommended|Unavailable|Available|Recommended|A|
|---|---|---|---|---|---|---|
|**PPS**|Not<br>Recommended|Recommended|Unavailable|Available|Available|A|
|**PPS-CF/GF**|Not<br>Recommended|**X1E**Available|Unavailable|Available|Recommended|A|



.* Please note that it only explains the filament compatibility with AMS / AMS lite from the perspective of filament loading and unloading. Long-term use also requires checking whether the roughness of the filament may wear out the internal filament feed channel of the AMS. 

*The PLA here refers to normal PLA, that is, PLA that does not contain carbon fiber (CF), glass fiber (GF) or other metal, inorganic non-metal fillers with high hardness and big particle size, , including PLA Basic, PLA Matte , PLA Tough, PLA Metal, PLA Silk, PLA Aero, PLA Dynamic, etc., excluding PLA-CF, PLA-GF, PLA Sparkle, PLA Marble, etc. 

## **Build Plate Settings** 

Glue Stick or Liquid Glue is recommended for better adhesion and easier removal on the build plate panel. It can also better protect the printing surface, especially when using the Bambu Engineering Plate. The following are the recommended bed temperatures of different filaments & glue combinations. 

|**Material**|**Glue Stick**|**Liquid Glue**|
|---|---|---|
|**PLA / PLA-CF**|35 - 65 °C|35 - 65 °C|
|**PETG / PETG-CF /**<br>**PETG HF / PETG Translucent**|60 - 80 °C|60 - 80 °C|
|**ABS**|90 - 100 °C|90 - 100 °C|
|**ASA**|90 - 100 °C|90 - 100 °C|
|**TPU**|30 - 45 °C|30 - 45 °C|
|**PET-CF/GF**|80 - 100 °C|80 - 100 °C|



https://wiki.bambulab.com/en/general/filament-guide-material-table 

5/10 

Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki 

3/18/26, 8:30 AM 

|**PC**|100 - 120 °C|Not Recommended|
|---|---|---|
|**PA / PA-CF/GF / PAHT-CF/GF**|90 - 110 °C|Not Recommended|



- A filament‘s’ softening temperature is the temperature at which the filament start to soften and deform. 

   - **When printing filament with a softening temperature below 60 ℃ (such as PLA, PVA, or TPU) and the heatbed temperature is set above 45 ℃, it is recommended to open the front door and remove the upper glass cover plate to avoid the filaments get soft and deform under the squeeze of the extruder,  which may result in abnormal extrusion or clogging.** When the ambient temperature is high, the actual chamber temperature may be higher, and the need to open the front door and/or remove the top cover is stronger; conversely, when the ambient temperature is low, the actual chamber temperature is usually relatively low, and the need to open the front door and/or remove the top cover is  weaker. 

   - **When printing filament with a glass transition temperature within 60 ℃ - 80 ℃ or so (such as PETG) and heatbed temperature is set above 60 ℃, it is recommended to open the front door and remove the upper glass cover plate to avoid the filaments get soft and deform under the squeeze of the extruder,  which may result in abnormal extrusion or clogging.** When the ambient temperature is high, the actual chamber temperature may be higher, and the need to open the front door and/or remove the top cover is stronger; conversely, when the ambient temperature is low, the actual chamber temperature is usually relatively low, and the need to open the front door and/or remove the top cover is  weaker. 

- Regularly clean the print surface with dish soap and hot water, which help eliminate dust or grease residue and avoid bad adhesion. 

- **Do not clean the print surface with Acetone** since it might damage the surface. 

- **Always wait a few minutes before removing the prints, to allow cooling down for easy removal and to avoid damaging the print surface.** 

|**Material**|**Bambu Cool**<br>**Plate / PLA**<br>**Plate**|**Bambu**<br>**Engineering**<br>**Plate**|**Bambu Smooth**<br>**PEI / High-**<br>**Temperature**<br>**Plate**|**Bambu**<br>**Textured**<br>**PEI Plate**|**Upper Glass**<br>**Cover Plate**<br>**Removal?**|
|---|---|---|---|---|---|
|**PLA**|35 - 45℃|45 - 65℃<br>**Require Glue**|45 - 65℃|45 - 65℃|**If bed > 45℃,**<br>**Recommended**|
|**Wood / Rock /**<br>**Metal-flled**<br>**PLA**|35 - 45℃|45 - 65℃<br>**Require Glue**|45 - 65℃|45 - 65℃|**If bed > 45℃,**<br>**Recommended**|
|**PLA-CF**|45  - 65℃|45 - 65℃<br>**Require Glue**|45 - 65℃|45 - 65℃|**If bed > 45℃,**<br>**Recommended**|



https://wiki.bambulab.com/en/general/filament-guide-material-table 

6/10 

Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki 

3/18/26, 8:30 AM 

**==> picture [557 x 22] intentionally omitted <==**

||26, 8:30 AM<br>Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki|26, 8:30 AM<br>Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki|26, 8:30 AM<br>Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki|26, 8:30 AM<br>Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki|26, 8:30 AM<br>Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki|26, 8:30 AM<br>Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki|26, 8:30 AM<br>Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki|
|---|---|---|---|---|---|---|---|
|||||||||
|||||||||
||**PVA**|35 - 45℃|45 - 65℃<br>**Require Glue**|45 - 65℃|45 - 65℃|**If bed > 45℃,**<br>**Recommended**||
||**TPU**|**Not**<br>**recommended**|30 - 35℃|35 - 45℃|35 - 45℃|**If bed > 45℃,**<br>**Recommended**||
||**PETG / PETG**<br>**HF /**<br>**PETG**<br>**Translucent**|**Not**<br>**recommended**|60 - 80℃|60 - 80℃|60 - 80℃|**If bed > 70℃,**<br>**Recommended**||
||**PETG-CF**|**Not**<br>**recommended**|60 - 80℃|60 - 80℃|60 - 80℃|**If bed > 70℃,**<br>**Recommended**||
||**ABS**|**Not**<br>**recommended**|90 - 100℃|90 - 100℃|90 - 100<br>℃|NO||
||**ASA**|**Not**<br>**recommended**|90 - 100℃|90 - 100℃|90 - 100<br>℃|NO||
||**PC**|**Not**<br>**recommended**|100 - 120℃|100 - 120℃|100 - 120<br>℃|NO||
||**PA**|**Not**<br>**recommended**|100 - 120℃|100 - 120℃|100 - 120<br>℃|NO||
||**PA-CF/GF,**<br>**PA6-CF/GF**<br>**PAHT-CF/GF**|**Not**<br>**recommended**|100 - 120℃|100 - 120℃|100 - 120<br>℃|NO||
||**PET-CF/GF**|**Not**<br>**recommended**|80 - 120℃|100 - 120℃|100 - 120<br>℃|NO||
||PPA-CF/GF|**Not**<br>**recommended**|100 - 120℃|100 - 120℃|100 - 120<br>℃|NO||
||PPS|**Not**<br>**recommended**|100 - 120℃|100 - 120℃|100 - 120<br>℃|NO||
|||||||||



https://wiki.bambulab.com/en/general/filament-guide-material-table 

7/10 

Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki 

3/18/26, 8:30 AM 

||PPS-CF/GF|**Not**<br>**recommended**|100 - 120℃|100 - 120℃|100 - 120<br>℃|NO|
|---|---|---|---|---|---|---|



## **Considerations:** 

1. The pairings between the materials and the heat bed plates are selected based on the characteristics of each material and the plate, but the user can choose the printing combination independently; 

2. In Bambu Studio, if the temperature of a heatbed in the material preset is set to 0 ℃, the software will prompt that the material is incompatible with slicing. Only when the bed temperature is manually changed to the desired setting (a non-zero value), will the prompt disappear, and the slicing operation will be performed according to the setting. 

3. Variations in the color and luster of the Engineering Plate appearance and the deletion of exposed metal areas are just minor adjustments to optimize the production process and surface quality. If the coating remains on the nozzle when it is wiped, it will be heated and melted before printing the model and squeezed out. Such changes do not affect leveling, LIDAR, adhesion, or range of use. You can purchase with confidence! 

4. The parameter settings for the Bambu Dual-Sided Textured PEI Plate apply to the **Golden Bambu Dual-Sided Textured PEI Plate** and the **Black Bambu Dual-Sided Textured PEI Plate** . 

5. The old engineering boards are not recommended for printing PLA filament. The ones currently sold are all new versions, which can be used with glue. 

## **Storage and Material Specifications** 

The state of the filaments has a crucial impact on the printing quality, especially for some filaments that are sensitive to moixture. **Every kind of filament has a tendency to absorb moisture from the air, resulting in getting damp.** During the printing process, this moisture can rapidly vaporize when the filament is heated to high temperatures within the nozzle. As a consequence, the melt filament gets expansion, increased fluidity, and air holes in it. This can result in various issues during printing, such as stringing, lack of material, holes, rough surfaces, and reduced strength. The more moisture the filament has absorb ( higher humidity in the environment and longer exposure time), the worse those issues tend to be. 

**Therefore, it is highly recommended to dry the filament and protect it with desiccant before printing the models, especially for those models that require a high level of appearance. If you are unsure whether the filament is dry enough, please dry it before printing, and then seal it with desiccant to protect it during use. To know more about filament drying and protecting, please visit:** https://wiki.bambulab.com/en/flament-acc/flament/dry-flament 

Material specifications may also help you choose suitable printing materials according to your application. For example, PLA is not recommended for a print used in a  environment where is about 50 ℃ or higher, as it may start to degrade and soften slowly. PETG, ABS, ASA, PC, and PA-CF/GF 、 PET-CF/GF might be better choices for highertemperature applications. 

https://wiki.bambulab.com/en/general/filament-guide-material-table 

8/10 

Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki 

3/18/26, 8:30 AM 

||||||||||
|---|---|---|---|---|---|---|---|---|
||||||||||
||**Material**|**Drying**<br>**Requirement**<br>**before Use**|**Drying**<br>**Condition**<br>**( Blast**<br>**Drying**<br>**Oven )**|**Drying**<br>**Condition**<br>（**AMS 2 Pro**）|**Drying**<br>**Condition**<br>（**AMS**<br>**HT**）|**Requirement**<br>**of**<br>**Protecting**<br>**Filament**<br>**with**<br>**Desiccant**<br>**during Use**|**Heat**<br>**Defection**<br>**Temperature**<br>**Level**||
||**PLA**|Recommended|55℃for<br>8 h|45℃for 12 h|45℃for<br>12 h|Optional|⭐⭐||
||**Wood/Rock/**<br>**Metal-flled**<br>**PLA**|Recommended|55℃for<br>8 h|45℃for 12 h|45℃for<br>12 h|Optional|⭐⭐||
||**PLA-CF**|Recommended|55℃for<br>8 h|45℃for 12 h|45℃for<br>12 h|Optional|⭐⭐||
||**PVA**|**Required**|55℃for<br>8 h|Not<br>recommended|85℃for<br>18 h|**Required**|⭐||
||**PETG**|Recommended|70℃for<br>8 h|65℃for 12 h|65℃for<br>12 h|Optional|⭐⭐⭐||
||**PETG HF /**<br>**PETG**<br>**Translucent**|**Required**|65℃for<br>8 h|65℃for 12 h|65℃for<br>12 h|**Required**|⭐⭐⭐||
||**PETG-CF**|Recommended|70℃for<br>8 h|65℃for 12 h|65℃for<br>12 h|Optional|⭐⭐⭐||
||**ABS**|Recommended|80℃for<br>8 h|Not<br>recommended|80℃for<br>8 h|Optional|⭐⭐⭐||
||**ASA**|Recommended|80℃for<br>8 h|Not<br>recommended|80℃for<br>8 h|Optional|⭐⭐⭐||
||**PC**|**Required**|80℃for<br>8 h|Not<br>recommended|80℃for<br>8 h|**Required**|⭐⭐⭐⭐||



https://wiki.bambulab.com/en/general/filament-guide-material-table 

9/10 

Filament guide - Printer, Nozzle, AMS, Build Plate, Glue Compatibility and Required Parameters | Bambu Lab Wiki 

3/18/26, 8:30 AM 

|||||||||
|---|---|---|---|---|---|---|---|
||**PA**|**Required**|80℃for<br>8 - 12 h|Not<br>recommended|85℃for<br>12 h|**Required**|⭐⭐⭐⭐|
||**PA-CF/GF**<br>**PAHT-**<br>**CF/GF**|**Required**|80℃for<br>8 - 12 h|Not<br>recommended|85℃for<br>12 h|**Required**|⭐⭐⭐⭐⭐|
||**PET-CF/GF**|**Required**|80℃for<br>8 - 12 h|Not<br>recommended|80℃for<br>12 h|**Required**|⭐⭐⭐⭐⭐|
||**TPU**|**Required**|70℃for<br>8 h|Not<br>recommended|75℃for<br>12 h|**Required**|⭐|
|||||||||
|||||||||



© 2026 Bambu Lab. All rights reserved. | Powered by Wiki.js Do Not Sell or Share My Personal Information 

https://wiki.bambulab.com/en/general/filament-guide-material-table 

10/10 

