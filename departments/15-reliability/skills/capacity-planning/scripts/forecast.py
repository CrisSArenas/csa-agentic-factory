#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""On which day is it full? Reads a CSV with a date and a number. Nothing is sent or changed.

    python3 forecast.py disk.csv --limit 500
    python3 forecast.py orders.csv --limit 380 --lead 30        30 days are needed for enlarging

The CSV has two columns (date as 2026-05-04, number). A header is fine.
It fits a straight line and a steady growth in percent, and takes the one that fits better.
It knows nothing about seasons, campaigns or a new large customer. Ask people about those.

Exit codes: 0 time enough, 1 decide now, 2 could not run, 3 no useful trend.
"""
import argparse
import csv
import math
import sys
from datetime import date, timedelta


def read(path):
    points = []
    with open(path, encoding="utf-8-sig", newline="") as file:
        for number, row in enumerate(csv.reader(file), 1):
            if len(row) < 2 or not row[0].strip():
                continue
            try:
                points.append((date.fromisoformat(row[0].strip()[:10]), float(row[1].strip())))
            except ValueError:
                if number > 1:
                    raise ValueError(f"line {number} is not a date and a number: {','.join(row)[:60]}") from None
    points.sort()
    if len({p[0] for p in points}) < 8:
        raise ValueError("at least 8 different days are needed")
    return points


def line(xs, ys):
    """Least squares. Return (start, slope)."""
    n, mx, my = len(xs), sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return my - slope * mx, slope


def spread(ys, guessed):
    """Typical distance between the line and reality."""
    return math.sqrt(sum((y - g) ** 2 for y, g in zip(ys, guessed)) / max(len(ys) - 2, 1))


def fit(points):
    """Return {'kind', 'at' (function of days), 'error', 'text'}."""
    first = points[0][0]
    xs, ys = [(d - first).days for d, _ in points], [v for _, v in points]
    start, slope = line(xs, ys)
    best = {"kind": "line", "at": lambda x: start + slope * x, "text": f"{slope * 30:+,.3g} in 30 days", "grows": slope > 0}
    best["error"] = spread(ys, [best["at"](x) for x in xs])
    if min(ys) > 0:
        log_start, log_slope = line(xs, [math.log(y) for y in ys])
        curve = {"kind": "growth", "at": lambda x: math.exp(min(log_start + log_slope * x, 700)), "text": f"{100 * (math.exp(log_slope * 30) - 1):+.1f}% in 30 days", "grows": log_slope > 0}
        curve["error"] = spread(ys, [curve["at"](x) for x in xs])
        if curve["error"] < 0.9 * best["error"]:
            best = curve
    return best, first, xs[-1]


def day_of(model, limit, begin, shift=0.0, horizon=3650):
    """First day on which the model, moved up by shift, reaches the limit."""
    for x in range(begin, begin + horizon):
        if model["at"](x) + shift >= limit:
            return x
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file")
    parser.add_argument("--limit", type=float, required=True, help="the number at which it must not arrive, for example 70%% of the disk")
    parser.add_argument("--lead", type=int, default=14, help="days that you need for enlarging (default 14)")
    args = parser.parse_args()
    try:
        points = read(args.file)
    except (OSError, ValueError, UnicodeDecodeError) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    model, first, last = fit(points)
    now, seen = points[-1][1], last + 1
    print(f"today     {now:,.4g} of {args.limit:,.4g} ({100 * now / args.limit:.0f}%), {len(points)} values over {seen} days")
    print(f"trend     {model['text']} ({'straight line' if model['kind'] == 'line' else 'steady growth'}), typical distance {model['error']:,.3g}")
    if now >= args.limit:
        print("full      already now")
        return 1
    change = abs(model["at"](last) - model["at"](0))
    if not model["grows"] or change < 2 * model["error"]:
        print("full      cannot be said. The trend is smaller than its noise, or it does not grow")
        return 3
    full, early = day_of(model, args.limit, last), day_of(model, args.limit, last, 2 * model["error"])
    if full is None:
        print("full      not within ten years")
        return 0
    when = lambda x: (first + timedelta(days=x)).isoformat()
    decide = (early if early is not None else full) - args.lead
    print(f"full      about {when(full)}, in a bad case {when(early)}")
    print(f"decide    until {when(decide)} ({args.lead} days are needed)")
    if full - last > seen / 2:
        print(f"careful   this looks {full - last} days ahead, and only {seen} days were seen. Repeat it each month")
    return 1 if decide <= last else 0


if __name__ == "__main__":
    sys.exit(main())
