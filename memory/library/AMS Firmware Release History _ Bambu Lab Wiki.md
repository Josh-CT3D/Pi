3/18/26, 8:58 AM 

AMS Firmware Release History | Bambu Lab Wiki 

󰋜 / ams / manual / ams-firmware-release-history 

## AMS Firmware Release History 

Historical firmware upgrades and notes/changes 

## **AMS version 00.01.06.62 (20250429)** 

## **Improvement** 

Optimize AMS RFID recognition detection to improve usage stability. 

## **AMS version 00.00.06.44 (20240722)** 

Updated the database to read the RFIDs of newly released filaments. 

## **AMS hub version 00.00.00.43 (20240722)** 

Fixed a low chance(<0.1%) filament loading failure issue with the AMS hub. 

## **Version AMS ota00.00.06.40** （ **20230921** ） 

## Functional Optimizations 

Optimized the protocol of filaments with AMS. 

## **AMS ota version 00.00.06.32(20230420)** 

## **New features** 

Added some new features. 

## **AMS** 版本 **00.00.05.96(20230207)** 

## **Bug fixes** 

1. [AMS]Fixed an issue where the remaining capacity display was inaccurate in some cases when the spool was nearly empty. 

## **AMS version 00.00.05.75** （ **20221217** ） 

## **New Features** 

## 1.[AMS] Supports AMS automatic refill. 

When a filament runs out, AMS automatically switches to a filament with identical properties, including brand, type, color, and print temperature. If it cannot find a material with the same properties, AMS will indicate that the current filament line is exhausted. To enable this feature, check "AMS Auto-Refill" on the AMS settings page. 

https://wiki.bambulab.com/en/ams/manual/ams-firmware-release-history 

1/4 

3/18/26, 8:58 AM 

AMS Firmware Release History | Bambu Lab Wiki 

## Note ： 

- a. Currently, re-reading filament RFID information and editing information for non-Bambu filaments are not supported during printing. Please configure the filament information before printing. 

- b. This function requires identical filament properties. We recommend using Bambu filaments as replacement materials, and non-Bambu filaments as replacement materials. 

## 2.[AMS] Support AMS addressing ID reset function 

Each AMS is assigned an ID after being connected to the printer. The printer displays AMSs in order of ID. The AMS has a roll mapping function, and the ID will not affect printing. If you need to reassign the AMS ID, please click "Reset AMS Information" on the AMS settings page. After clicking, the AMS will go offline. Please disconnect all AMS connections and connect to the AMS in the required order. Please refer to: 

## 3.[AMS]Support AMS remaining filament estimation 

AMS now estimates remaining filament length. This feature uses RFID technology for measurement, so when enabled, it only estimates remaining material for official Bambu Lab rolls. To enable this feature, select "Update Remaining Capacity" in the AMS configuration interface. Once enabled, AMS will estimate the remaining filament length after the next RFID read. Additionally, AMS will update the remaining length of the used roll during printing. Unplugging the cable will clear the remaining length information. 

## Note: 

- AMS can only estimate the remaining length after the RFID reader is read. It is recommended that after selecting this option, you can manually trigger an RFID reader, or use it in conjunction with "Plug-in Detection" and "Detection at Power On" to trigger the RFID reader by plugging or unplugging the device or cycling the power. The remaining roll length calculation is affected by many factors and is only an approximation of the remaining roll capacity. It does not accurately reflect the actual remaining roll length and is for reference only. 

## 4.[AMS] Support AMS humidity status indication. 

AMS now features a built-in hygrometer to help users monitor the desiccant's status. In the lower right corner of the AMS dashboard, an indicator shows the humidity level. 

This indicator uses color and a bar to represent the index. A higher number and green color indicate dry air and effective desiccant operation, while a red bar and a lower bar indicate ineffective desiccant operation and damp air. Effective desiccant can maintain the indicator at 4 or 5 bars. Ineffective desiccant can only maintain the indicator at 1 or 2 bars. It is best to store the desiccant pack in a dry box until a new one is installed. 

## Note: 

- A newly installed desiccant takes several hours to overnight to reduce the humidity inside the AMS to a stable, dry state. This time may be longer at lower temperatures. After replacing the new desiccant, wait several hours or a day until the environment inside the AMS stabilizes before checking the indicated level. Because the sensor is located near the bottom and cannot directly measure the temperature and humidity inside the chamber, we perform calculations based on the raw data to accurately estimate the effectiveness of the 

https://wiki.bambulab.com/en/ams/manual/ams-firmware-release-history 

2/4 

3/18/26, 8:58 AM 

AMS Firmware Release History | Bambu Lab Wiki 

desiccant. This calculated indication more accurately reflects the status of the desiccant in different scenarios. 

## **Feature Optimizations** 

- 1.[AMS] Optimize AMS filament tangle monitoring detection. 

2.[AMS]Added a tangle detection and recovery feature to the RFID reading process. If the AMS finds a tangeling filament during reading, it will attempt to recover the material line. If the recovery fails, the filament will be returned. 

## **Hub version 00.00.00.42** （ **20221217** ） 

## **Feature Optimizations** 

[HUB]Compatible with printer and AMS related functions. 

## **AMS 00.00.04.83** （ **20220926** ） 

## **Summary** 

- **Added HMS prompts for common AMS errors and support for broken material detection for multiple AMSs.** 

- **Added the ability to switch from AMS to spool holder printing without unplugging the cable.** 

- **Added AMS pre-assisted filament feeding.** 

- **Optimized AMS indicator light prompts.** 

- **Optimized the "Update on Insert" and "Update on Startup" options.** 

## **Added HMS prompts for common AMS errors and support for filament break detection in multiAMS setups** 

AMS now supports HMS error notifications for common errors. When an AMS exception occurs, users can view the HMS error code to identify the possible cause. AMS filament break detection during printing has also been improved. We have moved the filament exhaustion sensor from the AMS to the tool head. If the filament runs out while the AMS is loading, the old filament will be automatically flushed. 

## **Added the ability to switch from AMS to spool holder printing without unplugging the cable** 

Previously, AMS users needed to unplug the AMS cable before loading the spool holder with filament to print with some filaments not supported by AMS. This was a frustrating issue for users who placed their printer in an inaccessible area behind the machine. Therefore, our new firmware now provides an option to enable or disable AMS when starting a print. 

When the "Enable AMS" option is checked, AMS will be used for printing. If unchecked, the printer will pull the loaded filament from the spool holder. Users can now easily switch between AMS and the spool holder without unplugging the cable. 

## **Added AMS the auxiliary feeding function** 

https://wiki.bambulab.com/en/ams/manual/ams-firmware-release-history 

3/4 

3/18/26, 8:58 AM 

AMS Firmware Release History | Bambu Lab Wiki 

Due to resistance encountered during filament insertion, we have observed that some users experience difficulty when loading filament. In this firmware version, we have introduced the AMS auxiliary feeding function. Users can now select an empty slot on the touchscreen to activate the AMS's motor-assisted filament insertion. Once selected, the slot's motor will rotate at low speed for 10 seconds to facilitate filament loading. Simultaneously, the white LED on the AMS will enter a breathing mode (gradually brightening and dimming), indicating that the feature is enabled and users may proceed with assisted filament insertion. 

Note: Filament can still be loaded without motor assistance, as in previous firmware versions. 

## **Optimized AMS LED Indicator Signals** 

In this version, the LED indicators on the AMS have been fully redesigned with an updated signaling system: 

- Solid White: A filament spool is loaded in the slot but is not currently in use. You may unload the filament. 

- Breathing White: The slot is currently busy. Please do not attempt to unload the filament. 

- Red Indicators: A red light may appear in different patterns, indicating a potential AMS error. 

Please check the error message on the display or contact customer support for assistance. 

## **Optimized the "Detection During Insertion" and "Detection During Power-On" options** 

These options allow you to control when the AMS reads the RFID information of filaments. If you prefer not to update filament information every time a spool is inserted, you may disable the "Update on Insertion" option in the AMS settings. Alternatively, you can enable "Update on Startup" to ensure your material data remains up-to-date, particularly if filaments were replaced while the device was powered off and might otherwise be skipped during identification. 

Additionally, the AMS can now recall saved parameters for third-party filaments. When switching to a different spool, please remember to update its information accordingly. 

## **AMS 00.00.04.36** （ **20220809** ） 

1.[AMS]Fixed some AMS indicator fails to display error status under specific malfunctions 

## **AMS 00.00.04.26** （ **20220725** ） 

- 1.[AMS]Supports spool information mapping and automatic color matching 

- 2.[AMS]Supports broken filament Detection for AMS (Notice: this feature is under ongoing optimization) 

3.[AMS]Adapt to the feeding Mechanism increase the output of the assist motor 

- © 2026 Bambu Lab. All rights reserved. | Powered by Wiki.js Do Not Sell or Share My Personal Information 

https://wiki.bambulab.com/en/ams/manual/ams-firmware-release-history 

4/4 

