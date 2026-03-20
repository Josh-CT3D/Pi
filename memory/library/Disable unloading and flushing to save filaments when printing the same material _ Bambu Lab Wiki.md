Disable unloading and flushing to save filaments when printing the same material | Bambu Lab Wiki 

3/18/26, 8:34 AM 

󰋜 / ams / manual 

/ ams-not-unloading-to-save-filament 

## Disable unloading and flushing to save filaments when printing the same material 

## **Back round g** 

Currently, when using AMS to print, AMS automatically pulls the filament back inside the AMS at the end of printing. And when you restart the printing task, AMS reloads the filament to the tool head. 

At the same time, we have received feedback from some users, in the case that the same material is printed in consecutive multi-plate tasks, we do not want AMS to pull back the filament after printing, because the process of reloading will waste a certain amount of time, and the process of reloading and flushing will also cause a certain amount of material waste. This requirement can be achieved through the following Gcode modification. But note: 

1. Using AMS printing, if the filament is not unloaded after printing, the RFID reading function will be affected; 

2. Reloading the filament without flushing may cause the clog, so the modified Settings need to be restored when printing with a new material. 

## **O eration method p** 

Quickly jump to the corresponding model: P2S | H2D | H2S | H2C | A1 Series | X1 & P1 Series 

## **P2S** 

If the same filament is printed with AMS in multiple plates continuously, unloading and flushing can be turned off in the following ways to save material and time: 

1. In **Printer settings -> Machine G-code ->Machine end G-code** , delete the G-code that AMS pulls the filament back, as shown in the following figure: 

**==> picture [534 x 187] intentionally omitted <==**

https://wiki.bambulab.com/en/ams/manual/ams-not-unloading-to-save-filament 

1/11 

Disable unloading and flushing to save filaments when printing the same material | Bambu Lab Wiki 

3/18/26, 8:34 AM 

In this way, AMS will not pull back the filament after the printing is finished, and it can start quickly when the next printing task is initiated, which will save some time. **It should be noted that when AMS does not unload the filament and the material is still in the tool head, AMS is not in an idle state and cannot achieve functions such as reading RFID and estimating the remaining filament.** 

2. **In Printer settings -> Machine G-code ->Machine start G-code,** delete the Gcode that flushes the old material, as shown in the following figure: 

**==> picture [526 x 349] intentionally omitted <==**

This way, the printer will not flush the old filament before the next printing, which can save a certain amount of material. **But there is a certain risk of causing the clog at the hot end during the next printing, please operate with caution. Please restore the above modifications when printing other filaments to prevent clogging or color mixing.** 

## **H2D** 

If the same filament is printed with AMS in multiple plates continuously, unloading and flushing can be turned off in the following ways to save material and time: 

1. In **Printer settings -> Machine G-code ->Machine end G-code** , delete the G-code that AMS pulls the filament back, as shown in the following figure: 

https://wiki.bambulab.com/en/ams/manual/ams-not-unloading-to-save-filament 

2/11 

Disable unloading and flushing to save filaments when printing the same material | Bambu Lab Wiki 

3/18/26, 8:34 AM 

**==> picture [311 x 236] intentionally omitted <==**

**==> picture [534 x 324] intentionally omitted <==**

In this way, AMS will not pull back the filament after the printing is finished, and it can start quickly when the next printing task is initiated, which will save some time. **It should be noted that when AMS does not unload the filament and the material is still in the tool head, AMS is not in an idle state and cannot achieve functions such as reading RFID and estimating the remaining filament.** 

2. **In Printer settings -> Machine G-code ->Machine start G-code,** delete the Gcode that flushes the old material, as shown in the following figure: 

https://wiki.bambulab.com/en/ams/manual/ams-not-unloading-to-save-filament 

3/11 

Disable unloading and flushing to save filaments when printing the same material | Bambu Lab Wiki 

3/18/26, 8:34 AM 

**==> picture [534 x 325] intentionally omitted <==**

This way, the printer will not flush the old filament before the next printing, which can save a certain amount of material. **But there is a certain risk of causing the clog at the hot end during the next printing, please operate with caution. Please restore the above modifications when printing other filaments to prevent clogging or color mixing.** 

## **H2S** 

If the same filament is printed with AMS in multiple plates continuously, unloading and flushing can be turned off in the following ways to save material and time: 

**1.** In **Printer settings (1) -> Machine G-code(2) ->Machine end G-code** , delete the G-code that AMS pulls the filament back, as shown in the following figure(3): 

https://wiki.bambulab.com/en/ams/manual/ams-not-unloading-to-save-filament 

4/11 

Disable unloading and flushing to save filaments when printing the same material | Bambu Lab Wiki 

3/18/26, 8:34 AM 

**==> picture [526 x 336] intentionally omitted <==**

**==> picture [526 x 266] intentionally omitted <==**

In this way, AMS will not pull back the filament after the printing is finished, and it can start quickly when the next printing task is initiated, which will save some time. **It should be noted that when AMS does not unload the filament and the material is still in the tool head, AMS is not in an idle state and cannot achieve functions such as reading RFID and estimating the remaining filament.** 

https://wiki.bambulab.com/en/ams/manual/ams-not-unloading-to-save-filament 

5/11 

Disable unloading and flushing to save filaments when printing the same material | Bambu Lab Wiki 

3/18/26, 8:34 AM 

**2. In Printer settings -> Machine G-code ->Machine start G-code (1),** delete the Gcode that flushes the old material, as shown in the following figure: 

**==> picture [526 x 247] intentionally omitted <==**

This way, the printer will not flush the old filament before the next printing, which can save a certain amount of material. **But there is a certain risk of causing the clog at the hot end during the next printing, please operate with caution. Please restore the above modifications when printing other filaments to prevent clogging or color mixing.** 

## **H2C** 

If the same filament is printed with AMS in multiple plates continuously, unloading and flushing can be turned off in the following ways to save material and time: 

**1.** In **Printer settings (1) -> Machine G-code(2) ->Machine end G-code** , delete the G-code that AMS pulls the filament back, as shown in the following figure(3): 

https://wiki.bambulab.com/en/ams/manual/ams-not-unloading-to-save-filament 

6/11 

Disable unloading and flushing to save filaments when printing the same material | Bambu Lab Wiki 

3/18/26, 8:34 AM 

**==> picture [526 x 390] intentionally omitted <==**

**==> picture [526 x 144] intentionally omitted <==**

In this way, AMS will not pull back the filament after the printing is finished, and it can start quickly when the next printing task is initiated, which will save some time. **It should be noted that when AMS does not unload the filament and the material is still in the tool head, AMS is not in an idle state and cannot achieve functions such as reading RFID and estimating the remaining filament.** 

**2. In Printer settings -> Machine G-code ->Machine start G-code (1),** delete the Gcode that flushes the old material, as shown in the following figure: 

https://wiki.bambulab.com/en/ams/manual/ams-not-unloading-to-save-filament 

7/11 

Disable unloading and flushing to save filaments when printing the same material | Bambu Lab Wiki 

3/18/26, 8:34 AM 

**==> picture [526 x 248] intentionally omitted <==**

This way, the printer will not flush the old filament before the next printing, which can save a certain amount of material. **But there is a certain risk of causing the clog at the hot end during the next printing, please operate with caution. Please restore the above modifications when printing other filaments to prevent clogging or color mixing.** 

## **X1/P1 Series** 

If the same filament is printed with AMS in multiple plates continuously, unloading and flushing can be turned off in the following ways to save material and time: 

1. In **Printer settings -> Machine G-code ->Machine end G-code** , delete the G-code that AMS pulls the filament back, as shown in the following figure: 

**==> picture [534 x 255] intentionally omitted <==**

https://wiki.bambulab.com/en/ams/manual/ams-not-unloading-to-save-filament 

8/11 

Disable unloading and flushing to save filaments when printing the same material | Bambu Lab Wiki 

3/18/26, 8:34 AM 

In this way, AMS will not pull back the filament after the printing is finished, and it can start quickly when the next printing task is initiated, which will save some time. **It should be noted that when AMS does not unload the filament and the material is still in the tool head, AMS is not in an idle state and cannot achieve functions such as reading RFID and estimating the remaining filament.** 

2. **In Printer settings -> Machine G-code ->Machine start G-code,** delete the Gcode that flushes the old material, as shown in the following figure: 

**==> picture [534 x 195] intentionally omitted <==**

This way, the printer will not flush the old filament before the next printing, which can save a certain amount of material. **But there is a certain risk of causing the clog at the hot end during the next printing, please operate with caution. Please restore the above modifications when printing other filaments to prevent clogging or color mixing.** 

## **A1 Series** 

1. In **Printer settings -> Machine G-code ->Machine end G-code** , delete the G-code that AMS pulls the filament back, as shown in the following figure: 

https://wiki.bambulab.com/en/ams/manual/ams-not-unloading-to-save-filament 

9/11 

Disable unloading and flushing to save filaments when printing the same material | Bambu Lab Wiki 

3/18/26, 8:34 AM 

**==> picture [534 x 374] intentionally omitted <==**

2. **In Printer settings -> Machine G-code ->Machine start G-code,** delete the Gcode that flushes the old material, as shown in the following figure: 

https://wiki.bambulab.com/en/ams/manual/ams-not-unloading-to-save-filament 

10/11 

Disable unloading and flushing to save filaments when printing the same material | Bambu Lab Wiki 

3/18/26, 8:34 AM 

**==> picture [534 x 356] intentionally omitted <==**

Disabling the feed flush may cause clogs in the next print, and it is not recommended to turn it off. 

## **End Notes** 

We hope the detailed guide provided has been helpful and informative. 

If this guide does not solve your problem, please submit a technical ticket 󰏌 , we will answer your questions and provide assistance. 

If you have any suggestions or feedback on this Wiki, please leave a message in the comment area. Thank you for your support and attention! 

- © 2026 Bambu Lab. All rights reserved. | Powered by Wiki.js Do Not Sell or Share My Personal Information 

https://wiki.bambulab.com/en/ams/manual/ams-not-unloading-to-save-filament 

11/11 

