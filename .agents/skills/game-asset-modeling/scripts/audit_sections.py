"""Screen a regular station/offset elevation grid for a persistent quiet strip."""
import argparse
import csv
import json
import math
from pathlib import Path


def audit(path, width, max_cross_grade, max_long_grade):
    grid = {}
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            s, x, z = (float(row[k]) for k in ("station_m", "offset_m", "z_m"))
            if not all(math.isfinite(v) for v in (s, x, z)) or x in grid.setdefault(s, {}):
                raise ValueError("nonfinite or repeated sample")
            grid[s][x] = z
    stations = sorted(grid)
    if not stations:
        raise ValueError("empty grid")
    offsets = sorted(grid[stations[0]])
    if len(stations) < 2 or len(offsets) < 2 or any(sorted(g) != offsets for g in grid.values()):
        raise ValueError("need at least two stations and a common offset grid")
    ds = stations[1] - stations[0]
    dx = offsets[1] - offsets[0]
    if any(not math.isclose(b-a, step, rel_tol=1e-6, abs_tol=1e-8)
           for arr, step in ((stations, ds), (offsets, dx)) for a, b in zip(arr, arr[1:])):
        raise ValueError("grid spacing must be regular")
    span = max(1, math.ceil(width / dx - 1e-9))
    if span >= len(offsets):
        raise ValueError("grid is narrower than requested width")
    best = None
    for i in range(len(offsets) - span):
        band = offsets[i:i+span+1]
        start = previous = None
        for s in stations:
            heights = [grid[s][x] for x in band]
            if any(abs(b-a)/dx > max_cross_grade for a,b in zip(heights, heights[1:])):
                start = previous = None
                continue
            if start is None or any(abs(grid[s][x] - grid[previous][x])/ds > max_long_grade for x in band):
                start = s
            previous = s
            if best is None or s-start > best["length_m"]:
                best = {"start_m": start, "end_m": s, "length_m": s-start,
                        "left_offset_m": band[0], "right_offset_m": band[-1]}
    return {"station_step_m": ds, "offset_step_m": dx, "band_width_min_m": width,
            "max_cross_grade": max_cross_grade, "max_long_grade": max_long_grade,
            "longest_fixed_offset_strip": best,
            "scope": "Discrete geometry screen only; not swept clearance, traction, or a route solver."}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("sections", type=Path)
    p.add_argument("--width", type=float, required=True)
    p.add_argument("--max-cross-grade", type=float, required=True)
    p.add_argument("--max-long-grade", type=float, required=True)
    a = p.parse_args()
    vals = a.width, a.max_cross_grade, a.max_long_grade
    if not all(math.isfinite(v) and v >= 0 for v in vals) or a.width == 0:
        p.error("width must be positive and grade limits finite and nonnegative")
    try:
        print(json.dumps(audit(a.sections, *vals), indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError) as e:
        p.error(str(e))


if __name__ == "__main__":
    main()
