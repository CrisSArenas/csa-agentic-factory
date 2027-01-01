#!/usr/bin/env python3
"""Compare two eval runs case by case.

Part of CSA Agentic Factory by Cristian Arenas. Copyright 2026. Apache-2.0.
https://github.com/CrisSArenas/csa-agentic-factory

Each file has one JSON object per line: {"id": "a1", "group": "refund", "pass": true}
Several lines with the same id are repeats. A case passes when more than half of them pass.
"""
import argparse
import json
import math
import sys
from collections import defaultdict


def load(path):
    """Return {id: (group, share of passed repeats)}."""
    runs, groups = defaultdict(list), {}
    with open(path, encoding="utf-8") as lines:
        for number, line in enumerate(lines, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
                case_id, passed = str(row["id"]), row["pass"]
            except (ValueError, KeyError, TypeError) as error:
                raise ValueError(f"{path}:{number}: needs JSON with id and pass ({error})")
            if not isinstance(passed, bool):
                raise ValueError(f"{path}:{number}: pass must be true or false")
            runs[case_id].append(passed)
            groups[case_id] = str(row.get("group", "-"))
    return {key: (groups[key], sum(values) / len(values)) for key, values in runs.items()}


def coin_chance(better, worse):
    """Two-sided chance that a fair coin gives a split at least this uneven."""
    total = better + worse
    if total == 0:
        return 1.0
    tail = sum(math.comb(total, k) for k in range(min(better, worse) + 1)) / 2 ** total
    return min(1.0, 2 * tail)


def compare(old, new):
    """Compare the cases that are in both runs, for all and for each group."""
    shared = sorted(set(old) & set(new))
    groups = defaultdict(lambda: {"cases": 0, "old": 0, "new": 0, "better": [], "worse": []})
    for case_id in shared:
        before, after = old[case_id][1] > 0.5, new[case_id][1] > 0.5
        for name in ("ALL", new[case_id][0]):
            part = groups[name]
            part["cases"] += 1
            part["old"] += before
            part["new"] += after
            if after and not before:
                part["better"].append(case_id)
            if before and not after:
                part["worse"].append(case_id)
    return dict(groups)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compare two eval runs case by case.")
    parser.add_argument("old")
    parser.add_argument("new")
    args = parser.parse_args(argv)
    try:
        old, new = load(args.old), load(args.new)
    except (OSError, ValueError) as error:
        print(f"ERROR {error}", file=sys.stderr)
        return 2
    result = compare(old, new)
    if not result:
        print("ERROR the two runs share no case ids", file=sys.stderr)
        return 2
    only = len(set(old) ^ set(new))
    if only:
        print(f"NOTE {only} cases are in only one run and were left out")
    print(f"{'group':<16}{'cases':>6}{'old':>8}{'new':>8}{'better':>8}{'worse':>7}{'luck':>7}")
    for name in sorted(result, key=lambda key: (key != "ALL", key)):
        part = result[name]
        better, worse = len(part["better"]), len(part["worse"])
        print(f"{name:<16}{part['cases']:>6}{part['old'] / part['cases']:>8.1%}"
              f"{part['new'] / part['cases']:>8.1%}{better:>8}{worse:>7}{coin_chance(better, worse):>7.2f}")
    if result["ALL"]["worse"]:
        print("Worse now, read these first: " + ", ".join(result["ALL"]["worse"]))
    for name, data in (("old", old), ("new", new)):
        shaky = sum(0 < share < 1 for _, share in data.values())
        print(f"Shaky cases in {name} (repeats differ): {shaky} of {len(data)}")
    print("luck = chance that a coin gives this split. Above 0.05: no proof of a difference.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
