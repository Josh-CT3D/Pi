3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

󰋜 / x1 / troubleshooting / AMS-first-stage-feeder-fault 

## Abnormal AMS LED Status Troubleshooting 

This article introduces the common faults and solutions of abnormal AMS LED status 

## **Fault Descri tion p** 

1. After inserting a filament of approximately 10 cm in length, the AMS fails to detect the filament consistently, with the LED not lighting up or flashing white. 

2. When no filament is inserted, the AMS indicator remains solid white, continuously detecting the presence of filament. 

3. After inserting the filament, the AMS indicator turns solid white, but the motor remains unresponsive and the gear cannot rotate to pull in the filament. 

4. After inserting the filament, the AMS indicator turns solid white, and the motor can drive the gear to rotate, but the filament still cannot be pulled in. 

You can also judge the above abnormal conditions through the indicator status (AMS LED Status Explanation). 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

1/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 648] intentionally omitted <==**

## **Solution** 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

2/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

If the sensor at the filament inlet has false detection ( **filament present but not detected** or **no filament detected as present** ), this is usually caused by residual debris in the filament inlet or wear of the magnet, and only the filament inlet part needs to be processed. 

If the sensor at the filament inlet is normal, but the device cannot automatically pull in the filament after insertion, it may be that the feeding motor is working abnormally or there is filament debris inside. Please check and clean the interior of the AMS Feeder Unit. 

## **Disassembl y** 

## **Step 1: Remove the AMS Feeder Unit** 

First, refer to the Guide to Replacing the AMS Feeder Unit to remove the AMS Feeder Unit. 

**==> picture [451 x 300] intentionally omitted <==**

**Step 2: Separate the Top Cover and Base** 

Loosen the 4 screws marked in the figure, 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

3/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [557 x 737] intentionally omitted <==**

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

4/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 300] intentionally omitted <==**

Carefully separate the top cover and the base, Disconnect the cable from the mainboard of the feeder funnel unit. 

**==> picture [451 x 298] intentionally omitted <==**

Disconnect the cable from the mainboard of the feeder funnel unit. 

There may be white glue on the cable connector. Scrape off the white glue before pulling out the connector. 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

5/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 297] intentionally omitted <==**

**Step 3: Remove the Feeder Funnel Unit** 

Use an H2.0 screwdriver to press against the feeder funnel unit, lift the feeder funnel unit to a certain height, gradually apply downward force, and try to push out the pin. 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

6/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 302] intentionally omitted <==**

**==> picture [451 x 298] intentionally omitted <==**

Take out the pin and remove the feeder funnel unit. 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

7/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 300] intentionally omitted <==**

## **Step 4: Remove the Feeder Funnel Circuit Board** 

Unscrew the 2 screws marked in the figure, remove the circuit board, and carefully suction out the internal spring and magnet. 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

8/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 300] intentionally omitted <==**

**==> picture [451 x 300] intentionally omitted <==**

The spring and magnet are small in size. Please do not lose them. 

## **Troubleshootin O erations g p** 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

9/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

## **Step 1: Clean the Filament Inlet** 

Insert a short section of filament into the feeder funnel unit to push out blocked filament debris or broken filament. 

**==> picture [451 x 297] intentionally omitted <==**

**Step 2: Clean the Feeder Components** 

Use lint-free cloth or paper towels to clean the knurled wheel on the top cover and the gear on the base. 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

10/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 300] intentionally omitted <==**

**==> picture [451 x 302] intentionally omitted <==**

**Step 3: Reinstall the Motor Connection Cable** 

For cases where the motor does not work, you need to re-plug the motor connection cable. If the motor still does not work properly afterwards, the entire AMS Feeder Unit needs to be replaced. 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

11/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 330] intentionally omitted <==**

## **Step 4: Check Whether the Magnet Is Worn** 

If the magnet is worn, you need to replace it with a new feeder funnel unit. 

**==> picture [451 x 231] intentionally omitted <==**

## **Installation** 

## **Step 1: Install the Magnet and Circuit Board** 

Insert the magnet and spring into the hole. 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

12/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 300] intentionally omitted <==**

Place the circuit board and tighten the fixing screws. 

**==> picture [451 x 299] intentionally omitted <==**

**Step 2: Install the Feeder Funnel Unit** 

Reinstall the pin to fix the feeder funnel unit. 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

13/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 298] intentionally omitted <==**

**Step 3: Install the Top Cover and Base** 

Adjust the gear on the base to the angle shown in the figure below. 

**==> picture [451 x 299] intentionally omitted <==**

Slowly reinstall the top cover to ensure that the gear position remains unchanged after installation. 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

14/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 312] intentionally omitted <==**

Adjust the spring position. 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

15/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 300] intentionally omitted <==**

**==> picture [451 x 300] intentionally omitted <==**

Tighten the 4 fixing screws. 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

16/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [557 x 737] intentionally omitted <==**

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

17/18 

3/18/26, 8:35 AM 

Abnormal AMS LED Status Troubleshooting | Bambu Lab Wiki 

**==> picture [451 x 300] intentionally omitted <==**

## **Step 4: Install the AMS Feeder Unit** 

Refer to the Guide to Replacing the AMS Feeder Unit to install the AMS Feeder Unit into the AMS middle frame. 

## **Test Functionalit y** 

After inserting the filament, the AMS can automatically pull in the filament; the AMS can complete the filament loading and unloading operations. 

## **End notes** 

We hope this guide provides you with clear and practical assistance. 

If the problem is still not resolved, please submit a service ticket 󰏌 and attach your recent printer logs, relevant photos or other detailed information. Our technical team will answer your questions and provide support at any time. 

You can also visit Bambu AI 󰏌 , which can instantly answer common questions and provide you with operational guidance. 

- © 2026 Bambu Lab. All rights reserved. | Powered by Wiki.js Do Not Sell or Share My Personal Information 

https://wiki.bambulab.com/en/x1/troubleshooting/AMS-first-stage-feeder-fault 

18/18 

