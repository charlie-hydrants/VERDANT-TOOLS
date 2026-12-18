"""Screen a station ledger for pacing/measurement gaps. Does not drive lines."""
import argparse
import json
import math
from pathlib import Path


def number(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError(f"expected finite number, got {value!r}")
    return value


def union(spans):
    result = []
    for lo, hi in sorted(spans):
        if result and lo <= result[-1][1]:
            result[-1][1] = max(hi, result[-1][1])
        else:
            result.append([lo, hi])
    return result


def screen(ledger):
    length = number(ledger["length_m"])
    vehicle = number(ledger["vehicle_length_m"])
    if not 0 < vehicle < length or not isinstance(ledger["encounters"], list):
        raise ValueError("require 0 < vehicle length < route length, and an encounter list")
    by_start, all_spans, ids = [], [], set()
    inactive = {}
    for row in ledger["encounters"]:
        name, demand = row["id"], row["demand"]
        if not isinstance(name, str) or not name.strip() or name in ids:
            raise ValueError("encounter IDs must be nonempty and unique")
        if not isinstance(demand, str) or not demand.strip():
            raise ValueError(f"{name}: demand must be nonempty")
        ids.add(name)
        start, end = number(row["start_m"]), number(row["end_m"])
        if not 0 <= start < end <= length:
            raise ValueError(f"{name}: encounter bounds outside route or reversed")
        spans = []
        for lo, hi in row["active_m"]:
            lo, hi = number(lo), number(hi)
            if not start <= lo < hi <= end:
                raise ValueError(f"{name}: active span outside encounter or reversed")
            spans.append([lo, hi])
        for lo, hi in row.get("rests_m", []):
            lo, hi = number(lo), number(hi)
            if not start <= lo < hi <= end:
                raise ValueError(f"{name}: rest outside encounter or reversed")
            if any(a < hi and lo < b for a, b in spans):
                raise ValueError(f"{name}: active span includes a declared rest")
        if "inactive_reason" in row:
            reason = row["inactive_reason"]
            if spans or not isinstance(reason, str) or not reason.strip():
                raise ValueError(f"{name}: inactive_reason needs empty spans and an explanation")
            inactive[name] = reason.strip()
        merged = union(spans)
        all_spans.extend(merged)
        by_start.append((start, name, " ".join(demand.lower().split()), merged,
                         bool(str(row.get("standalone_reason") or "").strip())))
    by_start.sort()
    total = union(all_spans)
    gaps, prev = [], 0
    for lo, hi in total + [[length, length]]:
        if lo > prev:
            gaps.append({"start_m": prev, "end_m": lo, "length_m": lo - prev})
        prev = hi
    coverage = sum(hi - lo for lo, hi in total)
    return {
        "route_length_m": length,
        "recorded_active_m": coverage,
        "recorded_active_pct": round(100 * coverage / length, 2),
        "opening_to_first_recorded_active_m": total[0][0] if total else None,
        "three_largest_gaps_in_recorded_active_m": sorted(
            gaps, key=lambda x: (-x["length_m"], x["start_m"]))[:3],
        "unmeasured_encounters": [name for _, name, _, spans, _ in by_start if not spans and name not in inactive],
        "confirmed_inactive": inactive,
        "no_continuous_span_longer_than_vehicle": [
            name for _, name, _, spans, standalone in by_start
            if spans and not standalone and max(hi - lo for lo, hi in spans) <= vehicle],
        "adjacent_same_demand": [
            {"ids": [a[1], b[1]], "demand": a[2]}
            for a, b in zip(by_start, by_start[1:]) if a[2] == b[2]],
        "scope": "Based on supplied active spans only. Gaps and repeats are review cues, not failures; no terrain, traction, or passability judgment."
    }


def active_length(row):
    if not row["active_m"] and not row.get("inactive_reason"):
        return None
    return sum(hi - lo for lo, hi in union(row["active_m"]))


def compare(treatment, candidate):
    """Compare like IDs in two validated snapshots without assuming identical chainage."""
    planned = {r["id"]: r for r in treatment["encounters"]}
    built = {r["id"]: r for r in candidate["encounters"]}
    changes = []
    for name, before in planned.items():
        if name not in built:
            continue
        after = built[name]
        target, actual = active_length(before), active_length(after)
        delta = None if target is None or actual is None else actual - target
        changes.append({
            "id": name,
            "planned_active_m": target,
            "recorded_active_m": actual,
            "delta_m": delta,
            "demand_changed": before["demand"] != after["demand"],
            "bounds_changed": any(before[k] != after[k] for k in ("start_m", "end_m")),
            "intervals_changed": union(before["active_m"]) != union(after["active_m"]),
        })
    return {
        "missing_ids": sorted(planned.keys() - built.keys()),
        "added_ids": sorted(built.keys() - planned.keys()),
        "shorter_than_planned": [r["id"] for r in changes if r["delta_m"] is not None and r["delta_m"] < 0],
        "by_trial": changes,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("ledger", type=Path)
    p.add_argument("--treatment", type=Path, help="earlier ledger to compare by stable ID")
    args = p.parse_args()
    try:
        candidate = json.loads(args.ledger.read_text(encoding="utf-8"))
        result = screen(candidate)
        if args.treatment:
            treatment = json.loads(args.treatment.read_text(encoding="utf-8"))
            screen(treatment)
            result["comparison"] = compare(treatment, candidate)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, OverflowError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
