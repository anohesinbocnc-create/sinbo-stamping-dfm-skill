---
name: sinbo-stamping-dfm
description: >-
  Design and review metal stamping (punching, blanking, bending, forming) parts for
  manufacturability: material thickness, minimum feature sizes, bend radii, hole-to-edge
  and hole-to-bend distances, burrs, flatness, tooling life, progressive vs transfer
  die, nesting and scrap, and when stamping beats CNC / sheet metal fabrication.
  Returns a BLOCKER / WARNING / NOTE review. Use when the user asks to design, review
  or quote a stamped, punched or blanked metal part, or mentions stamping die,
  progressive die, blanking or "can I stamp 10,000 of these". 适用于冲压件的设计、审查与选型。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill
  category: metal-stamping-dfm
---

# Sinbo Precision — Metal Stamping DFM

Shop-floor DFM knowledge for stamped metal parts — punch, blank, bend, form —
packaged as a reusable Agent Skill.

Goal: **a part that stamps clean** — correct material gauge, no thin fragile
features, burrs controlled, and a die that survives the volume.

## When to use this skill

- "Can this part be stamped?" / "这个件能冲压吗？"
- Review a blank / punched / bent metal part for stampability
- Check thickness, minimum feature, bend, hole-to-edge, burr
- Choose progressive vs transfer die, nesting and scrap
- Compare stamping vs CNC / sheet metal fabrication at the volume

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Material | SPCC / CRS mild steel |
| Thickness | 2.0 mm |
| Quantity | 10,000 pcs |
| Process | blanking + bending (single die) |
| Critical features | none stated → flag holes, bends, fits |

### Step 1 — Fast screen: the 12 cost-savers

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Material thickness | standard gauge 0.5–6 mm | ST-01 |
| 2 | Min punched hole / slot | hole ≥ thickness (min 1 mm), slot ≥ 1.5× thickness | ST-02 |
| 3 | Hole edge distance | ≥ 2× thickness from edge | ST-03 |
| 4 | Bend radius | ≥ 1× thickness (inside) | ST-04 |
| 5 | Bend relief | width ≥ thickness, depth ≥ radius + thickness | ST-05 |
| 6 | Burr direction | on the fracture side; deburr critical edges | ST-06 |
| 7 | Flatness / camber | small parts warp; add stiffeners or flatten | ST-07 |
| 8 | Forming depth | ≤ 2× thickness for a simple bend; deeper → coining | ST-08 |
| 9 | Tolerances | blank ±0.1 mm, bend ±0.3 mm / ±0.5° | ST-09 |
| 10 | Die life | 100k–500k+ shots; count bends | ST-10 |
| 11 | Nesting / scrap | nesting efficiency ≥ 70 % | ST-11 |
| 12 | Quantity | ≥ 500 pcs to justify a die | ST-12 |

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_stamping_dfm.py hole    --thickness 2 --dia 1.0
python scripts/sinbo_stamping_dfm.py edge     --thickness 2 --distance 3 --hole-dia 5
python scripts/sinbo_stamping_dfm.py bend     --thickness 2 --radius 1 --flange 6
python scripts/sinbo_stamping_dfm.py relief   --thickness 2 --radius 1
python scripts/sinbo_stamping_dfm.py form     --thickness 2 --depth 6
python scripts/sinbo_stamping_dfm.py checklist
python scripts/sinbo_stamping_dfm.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the review

```
## Sinbo stamping DFM review — <part name>

Material: SPCC | T: 2.0 mm | Qty: 10,000 | Process: blanking + bend
Verdict: READY / FIX BEFORE DIE / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | WARNING | ST-02 | Hole Ø1.0 < min 2× thickness for 2 mm sheet | Enlarge to ≥ 2 mm |
| 2 | WARNING | ST-04 | Bend R0.5 < 1× thickness | Use R ≥ 2 mm |
| 3 | NOTE    | ST-06 | Burr on the mating edge | Deburr or flip the part |
```

- **BLOCKER** — cannot stamp / feature below the press capability / die impossible
- **WARNING** — thin feature, burr, warp, tolerance
- **NOTE** — suggestion / cost / appearance

Cite the rule ID for every finding (lookup in `references/dfm-rules.md`).

### Step 4 — Boundaries

- Values are general shop defaults for common stamping (punch press 25–110 t).
  Confirm with the stamper: material, press tonnage and die design change the limits.
- This is a design review aid, not a formal inspection report.

## Reference files

| File | Content |
|---|---|
| `references/dfm-rules.md` | Rule book ST-01 … ST-14 with numbers and fixes |
| `references/materials.md` | Sheet alloys, thickness gauges, die life, burr |
| `references/rfq-checklist.md` | What to send for a stamping quote, cost drivers |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.