#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Error budget and alarm limits for a goal.

    python3 slo_calc.py --slo 99.9
    python3 slo_calc.py --slo 99.9 --days 28 --events 12000000 --bad 9300 --day 12
    python3 slo_calc.py --chain 99.9 99.95 99.9      what can I promise if I need all of them?

Exit codes: 0 fine, 1 the budget is used up or will be before the end, 2 wrong input.
"""
import argparse
import math
import sys

# share of the budget, long window in hours, short window in minutes, what happens
WINDOWS = [(0.02, 1, 5, "wake somebody"), (0.05, 6, 30, "wake somebody"), (0.10, 72, 360, "ticket")]


def duration(seconds):
    seconds = int(round(seconds))
    parts = [(seconds // 86400, "d"), (seconds // 3600 % 24, "h"), (seconds // 60 % 60, "min"), (seconds % 60, "s")]
    shown = [f"{n} {unit}" for n, unit in parts if n]
    return " ".join(shown[:2]) or "0 s"


def burn_rate(share, hours, days):
    """Speed at which this share of the budget is gone in this time."""
    return share * days * 24 / hours


def chain(goals):
    return 100 * math.prod(g / 100 for g in goals)


def goal(text):
    value = float(text)
    if not 0 < value < 100:
        raise argparse.ArgumentTypeError("a goal is above 0 and below 100. 100% leaves no budget, and nobody reaches it")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--slo", type=goal, help="goal in percent, for example 99.9")
    parser.add_argument("--days", type=int, default=30)
    parser.add_argument("--events", type=int, help="all events in this time (or until --day)")
    parser.add_argument("--bad", type=int, help="bad events until now")
    parser.add_argument("--day", type=float, help="how many of the days are over")
    parser.add_argument("--chain", type=goal, nargs="+", metavar="GOAL", help="goals of everything that is needed for a request")
    args = parser.parse_args()
    if args.chain:
        print(f"together  {chain(args.chain):.3f}%, if each one fails by itself and you need all of them")
        if not args.slo:
            return 0
    if not args.slo or args.days < 1:
        parser.error("--slo or --chain is needed, and --days must be 1 or more")
    allowed = 1 - args.slo / 100
    print(f"budget    {round(allowed * 100, 6):g}% = {duration(args.days * 86400 * allowed)} of complete outage" + (f", or {args.events * allowed:,.0f} events" if args.events and not args.day else ""))
    print("\nalarm when the error rate is above, in both windows:")
    for share, hours, minutes, action in WINDOWS:
        rate = burn_rate(share, hours, args.days)
        limit = rate * allowed
        text = f"{limit * 100:.3g}%" if limit <= 1 else "never possible, leave this one out"
        print(f"  {text:>9}   {hours} h and {minutes} min   speed {rate:.3g}   {share:.0%} of the budget   {action}")
    if args.bad is None:
        return 0
    if not args.events:
        parser.error("--bad needs --events")
    passed = min(args.day or args.days, args.days)
    used = args.bad / (args.events / passed * args.days * allowed)
    print(f"\nreached   {100 * (1 - args.bad / args.events):.3f}%")
    print(f"used      {used:.0%} of the budget" + (f" after {passed:g} of {args.days} days" if args.day else ""))
    if used >= 1:
        print("empty. Now the agreed rule counts: repairs before new things")
        return 1
    if args.day and used > 0:
        end = passed / used
        if end < args.days:
            print(f"at this speed, it is empty on day {end:.0f}")
            return 1
        print(f"at this speed, {1 - used * args.days / passed:.0%} are left at the end")
    return 0


if __name__ == "__main__":
    sys.exit(main())
