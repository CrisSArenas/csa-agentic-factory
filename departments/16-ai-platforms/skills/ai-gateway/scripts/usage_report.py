#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Cost of AI calls by team, program or model, from a log with one JSON object in each line.

    python3 usage_report.py calls.jsonl --prices prices.json --by team
    python3 usage_report.py calls.jsonl --prices prices.json --by model --total-bill 841

A line:    {"model": "m1", "team": "shop", "usage": {...}}       usage as the maker sends it
prices.json, for a million tokens, with the date of your price list:
           {"m1": {"in": 4, "cached": 0.2, "write": 5, "out": 20}}

It understands the usage of Claude (input_tokens without the cached ones) and of OpenAI
(input_tokens or prompt_tokens with the cached ones inside). It never prints contents.

Exit codes: 0 fine, 1 a model has no price or the bill differs by more than 3 percent, 2 could not run.
"""
import argparse
import json
import sys


def tokens(usage):
    """Return (new, cached, written, out)."""
    if "cache_read_input_tokens" in usage or "cache_creation_input_tokens" in usage:
        return usage.get("input_tokens") or 0, usage.get("cache_read_input_tokens") or 0, usage.get("cache_creation_input_tokens") or 0, usage.get("output_tokens") or 0
    given = usage.get("input_tokens", usage.get("prompt_tokens")) or 0
    details = usage.get("input_tokens_details") or usage.get("prompt_tokens_details") or {}
    cached = min(details.get("cached_tokens") or 0, given)
    return given - cached, cached, 0, usage.get("output_tokens", usage.get("completion_tokens")) or 0


def price(counts, rates):
    new, cached, written, out = counts
    return (new * rates["in"] + cached * rates.get("cached", rates["in"]) + written * rates.get("write", rates["in"]) + out * rates["out"]) / 1e6


def read(lines):
    """Yield the objects. Raise ValueError with the number of a broken line."""
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            call = json.loads(line)
        except ValueError:
            raise ValueError(f"line {number} is not JSON") from None
        if not isinstance(call, dict):
            raise ValueError(f"line {number} is not an object")
        yield call


def report(calls, prices, by):
    """Return ({group: [calls, new, cached, written, out, cost]}, {model without price: calls}, calls without usage)."""
    groups, unknown, empty = {}, {}, 0
    for call in calls:
        usage, model = call.get("usage"), str(call.get("model"))
        if not isinstance(usage, dict):
            empty += 1
            continue
        counts = tokens(usage)
        row = groups.setdefault(str(call.get(by) or "(none)"), [0, 0, 0, 0, 0, 0.0])
        row[0] += 1
        for position, value in enumerate(counts, 1):
            row[position] += value
        if model in prices:
            row[5] += price(counts, prices[model])
        else:
            unknown[model] = unknown.get(model, 0) + 1
    return groups, unknown, empty


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("log")
    parser.add_argument("--prices", required=True)
    parser.add_argument("--by", default="team", help="field of the line: team, app, model, env ...")
    parser.add_argument("--total-bill", type=float, help="sum on the bill of the makers, for comparing")
    args = parser.parse_args()
    try:
        with open(args.prices, encoding="utf-8-sig") as file:
            prices = json.load(file)
        for model, rates in prices.items():
            if not isinstance(rates, dict) or "in" not in rates or "out" not in rates:
                raise ValueError(f"prices: {model} needs 'in' and 'out'")
        with open(args.log, encoding="utf-8-sig") as file:
            groups, unknown, empty = report(read(file), prices, args.by)
    except (OSError, ValueError, AttributeError) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    print(f"{args.by:20}{'calls':>10}{'cost':>12}{'per call':>11}{'cached':>8}{'out':>14}")
    for name, (count, new, cached, written, out, cost) in sorted(groups.items(), key=lambda g: -g[1][5]):
        everything = new + cached + written
        print(f"{name[:19]:20}{count:>10,}{cost:>12,.2f}{cost / count:>11.4f}{100 * cached / everything if everything else 0:>7.0f}%{out:>14,}")
    total = sum(row[5] for row in groups.values())
    print(f"{'sum':20}{sum(row[0] for row in groups.values()):>10,}{total:>12,.2f}")
    bad = False
    for model, count in unknown.items():
        print(f"no price for {model}: {count} calls are counted with 0")
        bad = True
    if empty:
        print(f"{empty} calls have no usage. Broken off while streaming?")
    if args.total_bill:
        gap = 100 * (args.total_bill - total) / args.total_bill
        print(f"bill {args.total_bill:,.2f}, difference {gap:+.1f}%" + (". Look for calls without the gateway" if gap > 3 else ""))
        bad = bad or abs(gap) > 3
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
