# Example — Sinbo stamping DFM review

**Input prompt:** "Review this stamped bracket for manufacturability: SPCC 2.0 mm,
hole Ø1.0 mm, bend R0.5 with a 6 mm flange, form depth 6 mm, 10,000 pcs."

**Calculator runs**

```text
$ python3 scripts/sinbo_stamping_dfm.py hole --thickness 2 --dia 1.0
￘1 in T2 → TOO SMALL (min 2 mm)
WARNING: Ø1 < min 2 mm (max(1, 1×T)) — enlarge or laser-cut

$ python3 scripts/sinbo_stamping_dfm.py bend --thickness 2 --radius 0.5 --flange 6
inside R0.5 (min 2), flange min 10 mm
WARNING: inside R0.5 < min 2 mm (1×T) — crack risk
WARNING: flange 6 mm < min 4×T+R = 10 mm

$ python3 scripts/sinbo_stamping_dfm.py form --depth 6 --thickness 2
form depth 6 mm in T2 → coining / multi-stage (max simple 4 mm)
WARNING: form depth 6 mm > 2×T = 4 mm — use coining or a forming die
```

**Output**

## Sinbo stamping DFM review — bracket

Material: SPCC | T: 2.0 mm | Qty: 10,000 | Process: blanking + bend
Verdict: **FIX BEFORE DIE**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | ST-02 | Hole Ø1.0 < min 2.0 mm (max(1, 1×T)) | Enlarge to ≥ 2 mm, or laser-cut the hole |
| 2 | BLOCKER | ST-04 | Bend R0.5 < 1× thickness (2 mm) → crack risk | Use R ≥ 2 mm |
| 3 | WARNING | ST-05 | Flange 6 mm < 4×T + R = 10 mm | Extend flange to ≥ 10 mm |
| 4 | WARNING | ST-08 | Form depth 6 mm > 2×T = 4 mm | Coining or a forming die |
| 5 | NOTE | ST-06 | Burr side not stated | State "deburr all edges" |

**Cost hints:** fixing #1–#2 avoids die rework and cracked parts in first runs.

> General shop defaults — confirm with the stamper.

> AI生成
