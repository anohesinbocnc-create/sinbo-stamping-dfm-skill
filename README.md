# Sinbo Stamping DFM Skill

> Agent Skill · metal stamping (blanking / punching / bending) design-for-manufacturability review
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) for reviewing stamped metal parts before
cutting a die: material gauge, minimum punched hole/slot, hole-to-edge distance,
bend radius, bend relief, burr, flatness, forming depth, tolerances, die life,
nesting and when stamping beats CNC / sheet metal fabrication.

It gives the agent a **12-point quick screen**, a **14-rule DFM rule book** (ST-01 …
ST-14), **sheet alloys / die life tables**, and a **zero-dependency calculator** for
hole, edge distance, bend, relief and forming-depth checks.

## What it covers

| Area | What the skill knows |
|---|---|
| Material | SPCC / CRS, galvanized, 304/316 stainless, aluminium 5052/3003, brass, copper; gauges 0.5–6 mm |
| Holes | min punched hole ≥ 1 mm / 1×T · min slot ≥ 1.5×T · hole edge ≥ 2×T |
| Bends | inside R ≥ 1×T · bend relief · flange ≥ 4×T + R |
| Forming | simple bend depth ≤ 2×T; deeper → coining / forming die |
| Burr / flatness | burr side, deburr, stiffeners, flatten |
| Tolerances | blank ±0.1 mm · bend ±0.3 mm / ±0.5° |
| Die | life 100k–500k+ shots · progressive vs transfer · nesting ≥ 70 % |
| Quantity | ≥ 500 pcs to justify a die |

## What's in the box

```
sinbo-stamping-dfm-skill/
├── SKILL.md                          # the skill (agents read this first)
├── references/
│   ├── dfm-rules.md                  # ST-01 … ST-14 rule book
│   ├── materials.md                  # sheet alloys, gauges, die life, burr
│   └── rfq-checklist.md             # what to send for a stamping quote
├── scripts/
│   └── sinbo_stamping_dfm.py         # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_stamping_dfm.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_stamping_dfm.py hole    --thickness 2 --dia 1.0
# Ø1 in T2 → TOO SMALL (min 2 mm)

python3 scripts/sinbo_stamping_dfm.py bend    --thickness 2 --radius 0.5 --flange 6
# inside R0.5 (min 2), flange min 10 mm
# WARNING: inside R0.5 < min 2 mm (1×T) — crack risk

python3 scripts/sinbo_stamping_dfm.py form    --depth 6 --thickness 2
# form depth 6 mm in T2 → coining / multi-stage (max simple 4 mm)
```

Commands: `hole` · `edge` · `bend` · `relief` · `form` · `checklist` · `list`.
Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Review this stamped bracket: SPCC 2.0 mm, hole Ø1.0 mm, bend R0.5 with a 6 mm
> flange, form depth 6 mm, 10,000 pcs."

The agent runs the calculator and answers in the `BLOCKER / WARNING / NOTE` format
citing ST rule IDs — see `examples/sample-review.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a manufacturing supplier in Dongguan, China offering metal stamping, sheet metal,
CNC machining, die casting and finishing. This skill packages the everyday stamping
DFM checks used before cutting a die.

> **Note:** values are general shop defaults for common stamping (25–110 t presses).
> Confirm with the stamper: material, tonnage and die design change the limits.
> This is a design review aid, not a formal inspection report.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ﾷ
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ﾷ
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ﾷ
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ·
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) ·
[sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ·
[sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) ·
[sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
