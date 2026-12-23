# Sinbo Precision — Metal Stamping DFM Rule Book

Rule IDs `ST-01` … `ST-14`. Shop defaults for metal stamping (blanking, punching,
bending, forming) with a punch press (25–110 t typical). Confirm with the stamper:
material, press tonnage and die design change the limits.

**Severity scale:** `BLOCKER` = cannot stamp / below press capability ·
`WARNING` = thin feature, burr, warp, tolerance · `NOTE` = suggestion.

Symbols: **T** = sheet thickness · **R** = bend radius · **d** = hole diameter.

---

### ST-01 — Material thickness

- Standard stamped gauges: **0.5–6.0 mm** (more common 0.5–3.0 mm).
- Thinner gauges (< 0.5 mm) are flimsy; thicker needs more tonnage and bigger tools.
- Material: SPCC / CRS mild steel, SGCC galvanized, 304/316 stainless, aluminium
  (5052/6061 sheet), brass, copper.
- **Fix:** pick a standard gauge; confirm press tonnage for thick / stainless.

### ST-02 — Minimum punched hole and slot

| Feature | Minimum |
|---|---|
| Punched hole Ø | ≥ 1.0 mm, ideally ≥ 1× thickness |
| Punched slot width | ≥ 1.5× thickness (min 1.0 mm) |
| Slot length ÷ width | ≤ 10 for clean shear |

- A hole smaller than the punch-die clearance can't form cleanly.
- **Fix:** enlarge; or laser-cut the small features and stamp the rest.

### ST-03 — Hole edge distance

- Hole centre ≥ **2× thickness** from any edge (min 2 mm).
- Closer holes tear / distort the edge.
- **Fix:** move the hole or add a reinforcement.

### ST-04 — Bend radius

- Inside bend radius **≥ 1× thickness** (min 1 mm).
- R < 1×T cracks the material on the outside of the bend.
- **Fix:** increase R; or anneal; or use a more bendable alloy.

### ST-05 — Bend relief

- Relief at inside corners: width ≥ **T**, depth ≥ **R + 1.5×T**.
- Without relief the corner tears.
- **Fix:** add a round-ended relief slot.

### ST-06 — Burrs

- Burr forms on the **fracture side** (the punch side) — plan which side is cosmetic.
- Deburr critical edges (ground / tumbled / vibratory).
- **Fix:** deburr or orient so the burr is hidden; state "deburr all edges".

### ST-07 — Flatness and camber

- Thin stamped parts warp / dish — add stiffening ribs, beads or flanges.
- Large flat parts: flatten (coining / leveling) after stamping.
- **Fix:** add beads / ribs; or flatten in the die.

### ST-08 — Forming depth

- Simple bend: depth ≤ **2× thickness** typical; deeper bends need coining / forming dies.
- Deep draws need a draw die (more stages).
- **Fix:** keep bends shallow; add stages for deep forms.

### ST-09 — Tolerances

| Feature | Typical | Tight |
|---|---|---|
| Blank length / width | ±0.1 mm | ±0.05 mm |
| Bend position | ±0.3 mm | ±0.15 mm |
| Bend angle | ±0.5° | ±0.25° |
| Hole position | ±0.1 mm | ±0.05 mm |
| Flatness (100 mm) | 0.5 mm | 0.2 mm |

- Springback and thickness variation make stamped dims softer than machined.
- **Fix:** state critical dims only; add coining for tight bends.

### ST-10 — Die life and stages

- Die life: 100k–500k+ shots (steel dies); more bends / forms = more stations.
- Progressive die: all ops in one die (fast, high volume).
- Transfer die: separate stations (more flexible, slower).
- **Fix:** count bends; choose progressive vs transfer by volume.

### ST-11 — Nesting and scrap

- Nesting efficiency ≥ **70 %** (sheet utilisation).
- Add carrier / skeleton bridges so parts don't fall through.
- **Fix:** nest parts together; share skeleton between part numbers.

### ST-12 — Quantity

- Sweet spot: **≥ 500 pcs** (die pays off).
- < 500 pcs: laser cutting / CNC / sheet metal fabrication cheaper.
- **Fix:** compare stamping vs fabrication at the volume.

### ST-13 — Material grain and anisotropy

- Bend across the rolling direction to avoid cracking.
- Stainless work-hardens → more springback.
- Galvanized steel: zinc fumes on weld (if welded).
- **Fix:** note grain direction; use a more bendable alloy.

### ST-14 — Secondary operations

- Deburring, tapping, welding, plating, painting, assembly.
- Tap after stamping (no tapped holes in the die unless special).
- **Fix:** plan the secondary ops in the quote.

---

## Cost notes

Stamping cost = **die (NRE)** + **press time** + **material** + **secondary**:

1. **Die** — steel tool, high one-off; more stations = more cost.
2. **Press time** — strokes per part × cycle time.
3. **Material** — sheet cost, nesting efficiency, scrap.
4. **Secondary** — deburr, tap, weld, plate.
5. **Quantity** — die amortised; break-even ~500–5,000 pcs.

**When stamping wins:** high volume flat / formed parts, repeatable, simple geometry.
**When it loses:** low volume, complex 3D, tight tolerance, prototyping.

> AI生成
