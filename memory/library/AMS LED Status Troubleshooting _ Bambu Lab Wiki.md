AMS LED Status Troubleshooting | Bambu Lab Wiki 

3/18/26, 8:34 AM 

󰋜 / x1 / troubleshooting / ams-led-status 

## AMS LED Status Troubleshooting 

This article provides information on how to troubleshoot AMS issues based on the LED lights 

## **Preface** 

During daily use of the AMS, you can determine if the AMS is functioning normally by observing the LED status of the first-stage feeder. 

## **Indicator Status** 

|**LED Status**|**AMS Status**|Remarks|
|---|---|---|
|4 white lights<br>blinking<br>sequentially|Normal state, all four slots are empty||
|White light<br>steady on|Normal state, flament is inserted in this slot and it<br>is idle||
|White light<br>breathing|Normal state, flament is inserted in this slot and it<br>is busy (feeding, reading RFID, etc.)||
|Red light single<br>fash|Error state, the frst-stage feeder detects flament,<br>but the hub does not. This may indicate an issue<br>with the feeder unit or a clog in the PTFE tube.|You can refer to<br>Disassemble and<br>Clean the AMS Hub to check for<br>clogs.|
|Red light double<br>fash|Error state, both the frst-stage feeder and the hub<br>detect flament. This may indicate a feed or<br>unload failure. Analysis is needed based on the<br>actual situation.||
|Red light<br>breathing|Error state, the corresponding slot had no flament<br>when printing started.**Returns to normal after**<br>**inserting flament.**||
|Red light steady<br>on|Error state, the frst-stage feeder detects no<br>flament, but the hub detects flament. This may<br>indicate flament broken inside the hub.|You can refer to<br>Disassemble and<br>Clean the AMS Hub to clear the<br>clog.|



https://wiki.bambulab.com/en/x1/troubleshooting/ams-led-status 

1/2 

AMS LED Status Troubleshooting | Bambu Lab Wiki 

3/18/26, 8:34 AM 

|All 4 slots<br>fashing red|Error state, AMS communication is abnormal.|You can refer to<br>AMS is not<br>detected by the printer for<br>troubleshooting.|
|---|---|---|
|LED light off|1. When flament is inserted into one slot, the<br>LEDs for the other empty slots remain off. This is<br>normal.<br>2. When all 4 slots are empty, if the LED for a<br>particular slot<br>remains off,it indicates a power<br>failure for that feeder. Check if the cable is<br>disconnected.|You can refer to<br>Replace the AMS<br>Feeder Unit to reinstall the cable<br>or perform a swap test.|



## **End Notes** 

We hope this guide has provided clear and practical support. 

If the issue remains unresolved, please submit a support ticket 󰏌 and include your recent printer logs and additional pictures or other details. Our technical team will review your request and provide detailed assistance. 

You can also visit Bambu AI 󰏌 ), which can instantly answer common questions and provide you with operational guidance. 

© 2026 Bambu Lab. All rights reserved. | Powered by Wiki.js Do Not Sell or Share My Personal Information 

https://wiki.bambulab.com/en/x1/troubleshooting/ams-led-status 

2/2 

