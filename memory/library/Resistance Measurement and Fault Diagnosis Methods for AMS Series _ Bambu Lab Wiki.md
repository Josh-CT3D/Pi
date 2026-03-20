Resistance Measurement and Fault Diagnosis Methods for AMS Series | Bambu Lab Wiki 

3/18/26, 8:36 AM 

/ troubleshooting_for_AMS_motherboard 

󰋜 / ams / troubleshooting 

## Resistance Measurement and Fault Diagnosis Methods for AMS 

## Series 

A Resistance Testing Guide for AMS Series Devices 

## **Phenomenon** 

When the AMS cannot be detected by the printer, users may observe blinking red (or white in some older AMS version) LEDs in all AMS slots, and the AMS tab will not appear on the printer screen. This issue is usually caused by a communication failure between the AMS and the printer. 

This document provides a method for using a multimeter to check the resistance across specific pins in the AMS connector cables. By comparing the measured values with known normal ranges, users can identify whether the AMS mainboard is likely malfunctioning. 

## **Tools needed** 

- Multimeter 

## **Applicable to AMS, AMS 2 Pro, and AMS HT** 

_**The test method and resistance range are the same for those three devices. The following explanation uses the AMS 2 Pro as an example:**_ 

## **Step One: Preparation** 

Disconnect the 6-pin cable at the filament buffer/AMS Hub side, keeping the AMS connected. Power off the device and let it sit for at least 1 minute to ensure the circuit is fully discharged, avoiding measurement errors. 

## **Step Two: Resistance Measurement Procedure** 

Use a multimeter to measure the resistance between the following pin combinations on the 6-pin interface. **A diagram showing the 6-pin cable interface is provided below:** 

**==> picture [450 x 183] intentionally omitted <==**

https://wiki.bambulab.com/en/ams/troubleshooting/troubleshooting_for_AMS_motherboard 

1/3 

Resistance Measurement and Fault Diagnosis Methods for AMS Series | Bambu Lab Wiki 

3/18/26, 8:36 AM 

**==> picture [376 x 235] intentionally omitted <==**

**----- Start of picture text -----**<br>
Pin Combination Normal Range (General) Measured Reference Value<br>AMS 2 Pro ： 4.41 kΩ<br>GND-sigA 4~5 kΩ AMS HT ： 4.46 kΩ<br>AMS ： 4.41 kΩ<br>AMS 2 Pro ： 5.13 kΩ<br>GND-sigB 5~6 kΩ AMS HT ： 5.33 kΩ<br>AMS ： 5.39 kΩ<br>AMS 2 Pro ： 9.03 kΩ<br>sigA-sigB 8~10 kΩ AMS HT ： 9.15 kΩ<br>AMS ： 9.15 kΩ<br>**----- End of picture text -----**<br>


⚠️ **Note** : Actual measured values may slightly vary due to ambient temperature, circuit aging, or instrument error, but should still fall within the normal range. 

## **Step Three: Fault Diagnosis:** 

If the measured resistance values fall outside the normal ranges listed above, the issue is likely a communication failure caused by a malfunctioning AMS mainboard. 

## **A licable to AMS lite pp** 

## **Step One: Preparation** 

Disconnect 4-pin cable between AMS lite and the printer. Power off the device and let it sit for at least 1 minute to ensure the circuit is fully discharged, avoiding measurement errors. 

## **Step Two: Resistance Measurement Procedure** 

Use a multimeter to measure the resistance between the following pin combinations on the 4-pin interface. **A diagram showing the 4-pin cable interface and resistance measurement points is provided below:** 

https://wiki.bambulab.com/en/ams/troubleshooting/troubleshooting_for_AMS_motherboard 

2/3 

Resistance Measurement and Fault Diagnosis Methods for AMS Series | Bambu Lab Wiki 

3/18/26, 8:36 AM 

**==> picture [488 x 241] intentionally omitted <==**

The normal resistance values between each of the two points shown in the diagram above are listed in the table below: 

**==> picture [369 x 72] intentionally omitted <==**

**----- Start of picture text -----**<br>
No. R1 R2 R3 R4 R5 R6<br>Resistance 320 Ω 130 kΩ 2.7 kΩ 130 kΩ 2.7 kΩ 130 kΩ<br>**----- End of picture text -----**<br>


## **Step Three: Fault Diagnosis** 

If the measured resistance values fall outside the normal ranges listed above, the issue is likely a communication failure caused by a malfunctioning AMS mainboard. 

© 2026 Bambu Lab. All rights reserved. | Powered by Wiki.js Do Not Sell or Share My Personal Information 

https://wiki.bambulab.com/en/ams/troubleshooting/troubleshooting_for_AMS_motherboard 

3/3 

