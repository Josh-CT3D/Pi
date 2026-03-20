# CT3D Material Reference
# RAG Reference File v1.0 | 2026-03-18
# Authoritative source for Pi's material recommendations and technical advice

---

## Quick-Select Matrix

| Use Case | Recommended | Alternate | Avoid |
|----------|-------------|-----------|-------|
| Cosmetic / display model | PLA | PETG | TPU, ABS |
| Functional mechanical part | PETG | CF-PETG | PLA |
| Outdoor / UV exposure | ASA | PETG | PLA, ABS |
| Flexible / snap-fit / grip | TPU 95A | — | PLA, PETG |
| High stiffness, low weight | CF-PETG | ABS | TPU |
| Food-safe prototype* | PETG | — | ABS, CF-PETG |
| High heat (> 60°C) | ABS or ASA | CF-PETG | PLA, PETG |
| Impact absorption | TPU 95A | PETG | PLA, CF-PETG |

*Food-safe: material only; post-processing and coating required for true food contact.

---

## Material Profiles

### PLA — Polylactic Acid
**Best for:** Cosmetic parts, prototypes, display models, low-stress applications

| Property | Value |
|----------|-------|
| Tensile Strength | 50 MPa |
| Flexural Modulus | 3.5 GPa (rigid) |
| Max Service Temp | ~55–60°C |
| UV Resistance | Poor |
| Layer Adhesion | Excellent |
| Printability | Easy — forgiving, low warp |
| Price Tier | $ |

**DfAM Notes:**
- Brittle under impact; avoid snap-fits or living hinges
- Degrades in direct sunlight over months
- Excellent for fine detail (0.1mm layers viable)

**When to upsell to PETG:** Any functional use, outdoor use, or client says "durable"

---

### PETG — Polyethylene Terephthalate Glycol
**Best for:** Functional parts, enclosures, brackets, moderate-duty mechanical components

| Property | Value |
|----------|-------|
| Tensile Strength | 50–53 MPa |
| Flexural Modulus | 2.1 GPa (semi-rigid) |
| Max Service Temp | ~75–80°C |
| UV Resistance | Moderate |
| Layer Adhesion | Very Good |
| Printability | Easy-Medium — minor stringing |
| Price Tier | $$ |

**DfAM Notes:**
- Slightly flexible — better impact resistance than PLA
- Prone to stringing; retraction tuning required
- Good chemical resistance (mild acids, alcohols)
- CT3D default for functional parts

---

### TPU 95A — Thermoplastic Polyurethane
**Best for:** Flexible parts, gaskets, grips, phone cases, vibration dampeners, snap-fits

| Property | Value |
|----------|-------|
| Shore Hardness | 95A (firm flex — like a running shoe sole) |
| Elongation at Break | 580% |
| Tensile Strength | 29 MPa |
| Max Service Temp | ~80°C |
| UV Resistance | Good |
| Printability | Moderate — requires slow speed (25–30mm/s) |
| Price Tier | $$$ |

**DfAM Notes:**
- Wall count matters for flexibility: 2 walls = very flexible, 4+ walls = semi-rigid
- Infill affects squish: 15% = soft, 40% = firm
- Stringing is common; expect post-processing
- Bowden extruder not recommended; direct drive preferred (CT3D printers are direct drive ✓)

**When a client says "strong but flexible":**
→ First clarify: Do they mean flex under load and return (TPU), or tough-and-not-brittle (PETG)?
→ "Flexible like rubber" → TPU | "Tough but won't crack" → PETG

---

### ASA — Acrylonitrile Styrene Acrylate
**Best for:** Outdoor enclosures, automotive parts, UV-resistant functional components

| Property | Value |
|----------|-------|
| Tensile Strength | 55 MPa |
| Max Service Temp | ~95–100°C |
| UV Resistance | Excellent (designed for outdoor use) |
| Layer Adhesion | Good |
| Printability | Medium — moderate warp, requires enclosure |
| Price Tier | $$ |

**DfAM Notes:**
- Warps more than PETG — brim and enclosure required for large parts
- Preferred over ABS for new designs: same heat resistance, better UV, lower toxicity
- Acetone smoothing possible (same as ABS)

---

### ABS — Acrylonitrile Butadiene Styrene
**Best for:** Legacy designs, acetone-smoothed cosmetic parts, high-heat applications

| Property | Value |
|----------|-------|
| Tensile Strength | 40 MPa |
| Max Service Temp | ~95–100°C |
| UV Resistance | Poor |
| Printability | Difficult — high warp, fumes, enclosure required |
| Price Tier | $$ |

**DfAM Notes:**
- CT3D preference: use ASA instead for new designs
- ABS used only when: client explicitly requests, or acetone smoothing is required
- Fumes require ventilation — note in production log

---

### CF-PETG — Carbon Fiber Reinforced PETG
**Best for:** High-stiffness structural parts, jigs, fixtures, tool holders, drone frames

| Property | Value |
|----------|-------|
| Tensile Strength | 60 MPa |
| Flexural Modulus | 5.5 GPa (significantly stiffer than base PETG) |
| Max Service Temp | ~80°C |
| UV Resistance | Moderate |
| Printability | Easy (despite CF content) — minimal warp |
| Price Tier | $$$$ |

**DfAM Notes:**
- Abrasive — hardened steel nozzle required (CT3D equipped ✓)
- Matte finish; not suitable for cosmetic parts requiring gloss
- Brittle perpendicular to fiber orientation — design with this in mind
- Strong upgrade from PETG when stiffness > toughness is needed

---

## Infill Recommendations by Use Case

| Use Case | Infill % | Pattern |
|----------|----------|---------|
| Display / cosmetic only | 10–15% | Lines or Gyroid |
| Light duty functional | 20% | Grid |
| Standard functional | 30–40% | Grid or Gyroid |
| High stress / load-bearing | 50–80% | Gyroid or Cubic |
| Near-solid (max strength) | 80–100% | Lines or Rectilinear |

**Gyroid** is CT3D default for functional parts — isotropic strength, good fatigue resistance.

---

## Wall Count Recommendations

| Application | Walls |
|-------------|-------|
| Cosmetic shell | 2–3 |
| Standard functional | 3–4 |
| Pressure / impact resistance | 4–6 |
| Load-bearing, structural | 6+ |
| Flexible TPU part (soft) | 2 |
| Flexible TPU part (firm) | 4–6 |

---

## DfAM Red Flags — Flag These Before Quoting

| Issue | Threshold | Risk |
|-------|-----------|------|
| Overhang angle | > 45° unsupported | Requires support; adds cost and post-processing |
| Bridge length | > 30mm unsupported | Sag and delamination risk |
| Wall thickness | < 0.8mm | Under-extrusion, fragility |
| Hole diameter (horizontal) | < 2mm | May not print cleanly; recommend drilling |
| Feature height (thin tower) | Height > 10× width | Wobble during print; may fail |
| Tolerance (fit part) | < 0.2mm clearance | Will not assemble; DfAM adjustment needed |

---

## CT3D Printer Capabilities (Reference)

| Spec | Value |
|------|-------|
| Printer Platform | Modix (large format) |
| Max Build Volume | [Handler to confirm] |
| Extruder Type | Direct Drive |
| Nozzle | Hardened Steel (standard) |
| Min Layer Height | 0.05mm |
| Max Layer Height | 0.4mm |
| Compatible Materials | PLA, PETG, TPU, ASA, ABS, CF-PETG, and most standard FDM filaments |
