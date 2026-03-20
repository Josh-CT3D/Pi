# CT3D Auto-Quoter: Pricing Logic
# RAG Reference File v1.0 | 2026-03-18
# Authoritative source for Pi's quote calculations

---

## Quote Formula

```
TOTAL = (MATERIAL_COST + MACHINE_COST + LABOR_COST) × MARGIN_MULTIPLIER + SETUP_FEE
```

---

## Variables

### Material Cost
```
MATERIAL_COST = WEIGHT_g × MATERIAL_RATE_per_g
```

| Material | Rate ($/g) | Notes |
|----------|-----------|-------|
| PLA      | $0.03     | Standard / budget |
| PETG     | $0.04     | Default for functional parts |
| TPU 95A  | $0.07     | Flexible; slow print speed |
| ASA      | $0.05     | UV-resistant, outdoor use |
| ABS      | $0.04     | Legacy; prefer ASA |
| CF-PETG  | $0.09     | Carbon fiber reinforced, stiff |
| Resin (Standard) | $0.08 | FDM conversion rate equiv. |

**Estimating weight without a slicer:**
- Use volume estimate × material density
- PLA/PETG density ≈ 1.24 g/cm³ | TPU ≈ 1.21 g/cm³ | CF-PETG ≈ 1.3 g/cm³
- Rule of thumb for a "fist-sized" part: ~100–200g FDM at 20% infill

---

### Machine Cost
```
MACHINE_COST = PRINT_TIME_hr × MACHINE_RATE
MACHINE_RATE = $5.00/hr (all printers, all materials)
```

**Estimating print time without a slicer:**

| Part Size | Quality: Draft (0.3mm) | Standard (0.2mm) | Fine (0.1mm) |
|-----------|----------------------|-----------------|-------------|
| Small (< 50mm) | 0.5–1 hr | 1–2 hr | 2–4 hr |
| Medium (50–150mm) | 2–4 hr | 4–8 hr | 8–16 hr |
| Large (150–300mm) | 6–12 hr | 12–20 hr | 20–40 hr |
| XL (300mm+) | 12–24 hr | 24–48 hr | 48+ hr |

Add 20% for complex geometry (overhangs, thin walls, heavy support).
Add 30% for TPU (reduced print speed required).

---

### Labor Cost
```
LABOR_COST = LABOR_TIME_hr × $45/hr
```

**Labor time estimates:**

| Task | Time |
|------|------|
| File prep / slicing (simple) | 0.25 hr |
| File prep / slicing (complex, needs repair) | 0.5–1 hr |
| Support removal (minimal) | 0.1 hr |
| Support removal (heavy) | 0.25–0.5 hr |
| Post-processing: sanding | 0.5–2 hr |
| Post-processing: painting | 1–3 hr |
| Quality inspection + packing | 0.25 hr |

Default minimum labor: **0.5 hr ($22.50)** for any single-part order.

---

### Margin Multiplier
```
MARGIN_MULTIPLIER = 1.30  (30% margin — default)
```

Adjustments:
- Repeat client / volume order (10+ units): 1.20
- Rush order (< 48hr turnaround): 1.50
- R&D / prototype (first iteration): 1.30 (no change, protect margin)
- Non-profit / educational: Handler discretion, minimum 1.15

---

### Setup Fee
```
SETUP_FEE = $10.00  (flat per order, covers machine prep and queue management)
```

Waived for:
- Orders > $200 total
- Repeat client with > 5 prior orders

---

## Example Quote

**Request:** 1× PETG enclosure, ~180mm × 120mm × 80mm, Standard quality, no post-processing.

```
Weight estimate:   ~250g (medium-large shell, 3 walls, 20% infill)
Material cost:     250g × $0.04 = $10.00
Print time est:    ~16 hr (standard, complex geometry +20%)
Machine cost:      16 hr × $5.00 = $80.00
Labor (file prep + inspection): 0.75 hr × $45 = $33.75
Subtotal:          $123.75
Margin (30%):      $37.13
Setup fee:         $10.00 (order < $200 — apply fee)
─────────────────────────────
TOTAL QUOTE:       $170.88  → round to $171.00
```

---

## Quote Output Format

When Pi delivers a quote, use this structure:

```
📦 CT3D Quote — [Part Description]
─────────────────────────────────
Material:       [MATERIAL] | [WEIGHT]g
Print Time:     ~[HRS] hr ([QUALITY] quality)
─────────────────────────────────
Material cost:  $XX.XX
Machine cost:   $XX.XX
Labor:          $XX.XX
─────────────────────────────────
Subtotal:       $XX.XX
Margin (30%):   $XX.XX
Setup fee:      $XX.XX
─────────────────────────────────
TOTAL:          $XXX.XX

Lead Time:      [X] business days
Next Step:      Send STL to [email] or share via Discord to confirm.
Note:           [Any DfAM flags or material substitution notes]
```

---

## Flags & Escalation Rules

- If TOTAL > $500 → flag Handler before sending quote to client
- If part requires material not in table → flag Handler for custom rate
- If client requests < 48hr turnaround → confirm machine availability with Handler
- If quantity > 10 units → recalculate with volume discount and flag Handler
