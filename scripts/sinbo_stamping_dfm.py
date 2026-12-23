#!/usr/bin/env python3
"""
sinbo_stamping_dfm.py — quick metal stamping DFM calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_stamping_dfm.py hole   --thickness 2 --dia 1.0
    python sinbo_stamping_dfm.py edge    --thickness 2 --distance 3 --hole-dia 5
    python sinbo_stamping_dfm.py bend    --thickness 2 --radius 1 --flange 6
    python sinbo_stamping_dfm.py relief  --thickness 2 --radius 1
    python sinbo_stamping_dfm.py form    --thickness 2 --depth 6
    python sinbo_stamping_dfm.py checklist
    python sinbo_stamping_dfm.py list
"""
from __future__ import annotations

import argparse
import json
import sys

CHECKLIST = [
    ("ST-01", "Material thickness", "standard gauge 0.5–6 mm"),
    ("ST-02", "Min hole / slot", "hole ≥ thickness (min 1 mm), slot ≥ 1.5× thickness"),
    ("ST-03", "Hole edge distance", "hole centre ≥ 2× thickness from edge"),
    ("ST-04", "Bend radius", "inside R ≥ 1× thickness"),
    ("ST-05", "Bend relief", "width ≥ thickness, depth ≥ radius + 1.5× thickness"),
    ("ST-06", "Burr direction", "fracture side; deburr critical edges"),
    ("ST-07", "Flatness / camber", "add stiffeners or flatten"),
    ("ST-08", "Forming depth", "bend ≤ 2× thickness; deeper → coining"),
    ("ST-09", "Tolerances", "blank ±0.1 mm, bend ±0.3 mm / ±0.5°"),
    ("ST-10", "Die life / stages", "count bends; progressive vs transfer"),
    ("ST-11", "Nesting / scrap", "nesting ≥ 70 %"),
    ("ST-12", "Quantity", "≥ 500 pcs to justify a die"),
]


def _r(x, nd=2):
    return round(float(x), nd)


def hole(thickness, dia):
    if thickness <= 0 or dia <= 0:
        raise SystemExit("thickness and dia must be > 0")
    min_dia = max(1.0, 1.0 * thickness)
    if dia < min_dia:
        verdict = "too small"
        warnings = [f"Ø{dia:g} < min {min_dia:g} mm (max(1, 1×T)) — enlarge or laser-cut"]
    else:
        verdict, warnings = "ok", []
    return {"thickness_mm": _r(thickness), "hole_dia_mm": _r(dia),
            "min_hole_mm": _r(min_dia), "verdict": verdict, "warnings": warnings}


def edge(thickness, distance, hole_dia):
    if thickness <= 0 or distance < 0 or hole_dia <= 0:
        raise SystemExit("invalid input")
    min_edge = 2.0 * thickness
    min_centre = min_edge + hole_dia / 2.0
    ok = distance >= min_centre
    return {"thickness_mm": _r(thickness), "hole_dia_mm": _r(hole_dia),
            "centre_distance_mm": _r(distance), "min_centre_mm": _r(min_centre),
            "verdict": "ok" if ok else "too close",
            "warnings": [] if ok else [f"hole centre {distance:g} mm < required {min_centre:g} mm (2T + d/2)"]}


def bend(thickness, radius, flange=None):
    if thickness <= 0 or radius < 0:
        raise SystemExit("invalid input")
    min_r = max(1.0, thickness)
    min_flange = 4.0 * thickness + radius
    out = {"thickness_mm": _r(thickness), "inside_radius_mm": _r(radius),
           "min_inside_radius_mm": _r(min_r), "min_flange_mm": _r(min_flange, 1),
           "warnings": []}
    if radius < min_r:
        out["warnings"].append(f"inside R{radius:g} < min {min_r:g} mm (1×T) — crack risk")
    if flange is not None and flange < min_flange:
        out["warnings"].append(f"flange {flange:g} mm < min 4×T+R = {min_flange:g} mm")
    return out


def relief(thickness, radius):
    if thickness <= 0 or radius < 0:
        raise SystemExit("invalid input")
    width = max(1.0, thickness)
    depth = radius + 1.5 * thickness
    return {"thickness_mm": _r(thickness), "inside_radius_mm": _r(radius),
            "min_relief_width_mm": _r(width, 1), "min_relief_depth_mm": _r(depth, 1)}


def form(depth, thickness):
    if depth <= 0 or thickness <= 0:
        raise SystemExit("invalid input")
    max_depth = 2.0 * thickness
    ok = depth <= max_depth
    return {"thickness_mm": _r(thickness), "form_depth_mm": _r(depth, 1),
            "max_simple_depth_mm": _r(max_depth, 1),
            "verdict": "simple bend ok" if ok else "coining / multi-stage",
            "warnings": [] if ok else [f"form depth {depth:g} mm > 2×T = {max_depth:g} mm — use coining or a forming die"]}


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_stamping_dfm.py",
                               description="Sinbo Precision — metal stamping DFM calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("hole", "minimum punched hole")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--dia", type=float, required=True)

    s = add("edge", "hole centre distance to edge")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--distance", type=float, required=True)
    s.add_argument("--hole-dia", type=float, required=True)

    s = add("bend", "bend radius and flange")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--radius", type=float, required=True)
    s.add_argument("--flange", type=float, default=None)

    s = add("relief", "bend relief width and depth")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--radius", type=float, required=True)

    s = add("form", "forming depth vs thickness")
    s.add_argument("--depth", type=float, required=True)
    s.add_argument("--thickness", type=float, required=True)

    add("checklist", "print the 12-point quick screen")
    add("list", "dump all data as JSON")

    args = p.parse_args(argv)

    if args.cmd == "hole":
        r = hole(args.thickness, args.dia)
        txt = f"Ø{r['hole_dia_mm']:g} in T{r['thickness_mm']:g} → {r['verdict'].upper()} (min {r['min_hole_mm']:g} mm)"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "edge":
        r = edge(args.thickness, args.distance, args.hole_dia)
        txt = f"hole Ø{r['hole_dia_mm']:g} centre {r['centre_distance_mm']:g} mm from edge → {r['verdict'].upper()} (need ≥ {r['min_centre_mm']:g} mm)"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "bend":
        r = bend(args.thickness, args.radius, args.flange)
        txt = f"inside R{r['inside_radius_mm']:g} (min {r['min_inside_radius_mm']:g}), flange min {r['min_flange_mm']:g} mm"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "relief":
        r = relief(args.thickness, args.radius)
        txt = f"bend relief ≥ {r['min_relief_width_mm']:g} mm wide × {r['min_relief_depth_mm']:g} mm deep"
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "form":
        r = form(args.depth, args.thickness)
        txt = f"form depth {r['form_depth_mm']:g} mm in T{r['thickness_mm']:g} → {r['verdict']} (max simple {r['max_simple_depth_mm']:g} mm)"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<6} {name:<26} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        if args.json:
            print(json.dumps([{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST], indent=2))
        else:
            print("Sinbo stamping quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({}, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())