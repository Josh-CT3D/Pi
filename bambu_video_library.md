This is a high-value data set for Pi-Core. By synthesizing these technical videos into a structured Markdown format, we are giving the agent the "visual experience" of a technician in text form. 

Below is the content for your `bambu_video_library.md` file. You should save this directly into `~/openclaw/memory/machines/`.

---

# 📺 Bambu Lab Technical Video Knowledge Base
> **Source:** Official Bambu Lab & Certified Technical Partners (YouTube)  
> **Target Units:** A1, P1S, AMS  
> **Optimization:** RAG-Ready for Pi-Core (Gemini 3.1 Pro)

## 🖨️ Section 1: Bambu Lab A1 Series

### Video: A1 Full Maintenance Walkthrough
**Synopsis:** Comprehensive guide to the manufacturer-recommended maintenance schedule to prevent step loss and extrusion artifacts.
**Concise Technical Data:**
* **Weekly Tasks:** * Inspect **Hot End** for filament residue.
    * Clean **Part Cooling Fans** using canned air/vacuum.
* **Monthly Tasks:** * Lubricate **X & Y Axis Rails** (Use synthetic oil, avoid WD-40 unless specified as a cleaner).
    * Check **Filament Cutter** for wear; replace if cuts are jagged.
* **Quarterly (3 Months):** * Grease **Z-Axis Lead Screws** (White Lithium Grease).
    * Lubricate **Idler Pulleys**.
* **Extruder Inspection:** Check for "gear floss" (shaved filament) in the dual-gear assembly.

### Video: A1 Nozzle & Heatbed Troubleshooting
**Synopsis:** Resolving "Step Loss" and "Heatbed Connection" errors.
**Key Troubleshooting:**
* **Error: Y-Axis Step Loss:** Often caused by cable drag or debris in the rail.
* **Heatbed Recall Note:** Ensure the heatbed cable protector (v2) is installed to prevent fatigue.

---

## 🖨️ Section 2: Bambu Lab P1 Series (P1S Focus)

### Video: P1S Setup & Carbon Rod Maintenance
**Synopsis:** Technical overview of the CoreXY motion system and the specific care required for carbon fiber components.
**Concise Technical Data:**
* **Carbon Rod Care:** **CRITICAL:** Do NOT lubricate X-axis carbon rods. Clean only with 99% Isopropyl Alcohol (IPA) to remove dust. Lubricant causes premature wear on these bushings.
* **Lead Screw Greasing:** P1S uses three Z-screws. Apply grease with the bed homed, then cycle the bed to the bottom to distribute.
* **Chamber Fan:** In P1S (Enclosed), the chamber fan requires cleaning every 1-2 months to maintain proper air filtration/cooling for PLA.

---

## 🎨 Section 3: AMS (Automated Material System)

### Video: AMS Internal Hub & Feeder Repair
**Synopsis:** Diagnosing "Failed to pull back filament" and "Motor Overload" errors.
**Concise Technical Data:**
* **Feeding Path:** AMS -> Internal Hub -> PTFE Tube -> Buffer -> Toolhead.
* **Common Failure Point:** **Feeder Funnels.** Check for "grooving" where filament enters the AMS; worn funnels cause friction.
* **The "Failed to Pull Back" Fix:** Usually a small piece of broken filament in the **Internal Hub**. Requires disassembly of the AMS tray (2 screws) to access the hub.
* **PTFE Tube Maintenance:** Replace PTFE tubes if they show internal scuffing or if the "bend radius" has flattened over time.

### Video: AMS Support Shaft & Bearing Alignment
**Synopsis:** Fixing "Loud Grinding" or "Spool Stuck" issues.
**Key Troubleshooting:**
* Verify the rubber rollers are seated correctly on the support shafts.
* Check the **AMS Motherboard** connections if one specific slot (1-4) fails to respond while others work.

---

## 🛠️ Section 4: Global Troubleshooting (All Models)

### Video: Mastering Flexible Filaments (TPU/TPE)
**Synopsis:** Why TPU is restricted in the AMS and how to bypass for technical prints.
**Technical Constraint:**
* **AMS Compatibility:** TPU (95A or softer) is **NOT** supported in the AMS due to "jamming" in the feeders.
* **Workaround:** Use the external spool holder and bypass the AMS via a Y-splitter or direct PTFE connection.
* **Calibration:** For flexible prints, reduce **Max Volumetric Speed** to 3-5 $mm^3/s$ to prevent under-extrusion.

---