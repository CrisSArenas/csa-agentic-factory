#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Compare two bills and show the largest differences. Files stay on your computer.

    python3 cost_diff.py new.csv old.csv
    python3 cost_diff.py new.csv old.csv --by RegionName --cost EffectiveCost
    python3 cost_diff.py new.csv old.csv --units 48200 41000      cost for each order, customer ...

It reads any CSV with one column for a name and one for money, such as FOCUS exports,
AWS Cost Explorer (by month, services as rows), Azure Cost Management or Google Cloud reports.

Exit codes: 0 compared, 1 the sum grew by more than --limit percent, 2 could not run.
"""
import argparse
import csv
import sys

COST = ["effectivecost", "billedcost", "cost", "costinbillingcurrency", "pretaxcost", "unblendedcost", "lineitem/unblendedcost", "subtotal", "amount"]
NAME = ["servicename", "service", "servicedescription", "service description", "metercategory", "lineitem/productcode", "productname", "name"]


def number(text):
    """Read 1,234.50 and 1.234,50 and (12.00) and $5. Return None if it is not a number."""
    text = (text or "").strip()
    for sign in "$€£\u00a0 '":
        text = text.replace(sign, "")
    negative = text.startswith("(") and text.endswith(")")
    text = text.strip("()")
    if "," in text and "." in text:
        text = text.replace(",", "") if text.rfind(".") > text.rfind(",") else text.replace(".", "").replace(",", ".")
    elif text.count(",") == 1 and len(text.split(",")[1]) != 3:
        text = text.replace(",", ".")
    else:
        text = text.replace(",", "")
    try:
        return -float(text) if negative else float(text)
    except ValueError:
        return None


def column(header, wanted, choices, what):
    small = {h.strip().lower(): h for h in header}
    for name in [wanted.lower()] if wanted else choices:
        if name in small:
            return small[name]
    raise ValueError(f"no column for {what}. Name it with --{'cost' if what == 'money' else 'by'}. Found: {', '.join(header[:12])}")


def read(path, by=None, cost=None):
    """Return ({name: sum}, rows that could not be read)."""
    with open(path, encoding="utf-8-sig", newline="") as file:
        sample = file.read(4096)
        file.seek(0)
        first = sample.splitlines()[0] if sample.strip() else ""
        rows = csv.DictReader(file, delimiter=max(",;\t", key=first.count))
        if not rows.fieldnames:
            raise ValueError(f"{path} is empty")
        name_column, cost_column = column(rows.fieldnames, by, NAME, "the name"), column(rows.fieldnames, cost, COST, "money")
        sums, unread = {}, 0
        for row in rows:
            name, value = (row.get(name_column) or "").strip() or "(no name)", number(row.get(cost_column))
            if name.lower().rstrip(":") in ("total", "sum", "service total", "total costs", "grand total"):
                continue
            if value is None:
                unread += 1
                continue
            sums[name] = sums.get(name, 0.0) + value
    if not sums:
        raise ValueError(f"{path}: no numbers in the column {cost_column}")
    return sums, unread


def compare(new, old):
    """Return rows (name, new, old, difference), largest difference first."""
    rows = [(name, new.get(name, 0.0), old.get(name, 0.0), new.get(name, 0.0) - old.get(name, 0.0)) for name in set(new) | set(old)]
    return sorted(rows, key=lambda r: (-abs(r[3]), r[0]))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("new")
    parser.add_argument("old")
    parser.add_argument("--by", help="column with the name, for example ServiceName")
    parser.add_argument("--cost", help="column with the money, for example EffectiveCost")
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--units", type=float, nargs=2, metavar=("NEW", "OLD"), help="number of orders or customers in both months")
    parser.add_argument("--limit", type=float, help="exit with 1 if the sum grew by more than this percent")
    args = parser.parse_args()
    try:
        (new, bad_new), (old, bad_old) = read(args.new, args.by, args.cost), read(args.old, args.by, args.cost)
    except (OSError, ValueError, UnicodeDecodeError) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    rows = compare(new, old)
    shown, rest = rows[:args.top], rows[args.top:]
    if rest:
        shown.append((f"({len(rest)} others)", sum(r[1] for r in rest), sum(r[2] for r in rest), sum(r[3] for r in rest)))
    total_new, total_old = sum(new.values()), sum(old.values())
    print(f"{'new':>12}{'old':>12}{'diff':>12}  what")
    for name, a, b, diff in shown + [("sum", total_new, total_old, total_new - total_old)]:
        mark = "  (new)" if b == 0 and a > 0 and not name.startswith("(") else "  (gone)" if a == 0 and b > 0 and not name.startswith("(") else ""
        print(f"{a:>12,.0f}{b:>12,.0f}{diff:>+12,.0f}  {name}{mark}")
    growth = 100 * (total_new - total_old) / total_old if total_old > 0 else None
    if growth is not None:
        print(f"\n{growth:+.1f}%")
    if args.units and min(args.units) > 0:
        print(f"for each unit: {total_new / args.units[0]:.4f} now, {total_old / args.units[1]:.4f} before")
    if bad_new or bad_old:
        print(f"{bad_new + bad_old} rows had no number and were left out")
    return 1 if args.limit is not None and growth is not None and growth > args.limit else 0


if __name__ == "__main__":
    sys.exit(main())
