#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Compare what may be reachable from outside with what was found. It reads two files and sends nothing.

    python exposure_diff.py agreed.csv found.csv
    python exposure_diff.py agreed.csv found.csv --today 2027-01-15

agreed.csv   the table in git: address, owner, reason, next_look (see assets/exposure.csv)
found.csv    a list of what answers today, with at least the column address

Exit codes: 0 the same and complete, 1 something is new or incomplete, 2 could not run.
"""
import argparse
import csv
import datetime as dt
import sys


def read(path):
    """Return {address: row}. Capital letters, a final dot and https:// do not matter."""
    with open(path, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        names = {(n or "").strip().lower(): n for n in reader.fieldnames or []}
        if "address" not in names:
            raise ValueError(f"{path}: the column address is missing")
        rows = {}
        for raw in reader:
            row = {short: (raw.get(name) or "").strip() for short, name in names.items()}
            address = row["address"].lower().split("://")[-1].split("/")[0].rstrip(".")
            if address:
                rows[address] = row
    return rows


def compare(agreed, found, today):
    """Return a list of (kind, address, text)."""
    out = [("NEW", a, "answers, and is not agreed. Give it an owner and a reason, or close it") for a in found if a not in agreed]
    for address, row in agreed.items():
        missing = [name for name in ("owner", "reason") if row.get(name, "").lower() in ("", "unknown", "?", "-")]
        if missing:
            out.append(("INCOMPLETE", address, f"has no {' and no '.join(missing)}"))
        if address not in found:
            out.append(("GONE", address, "is agreed, and does not answer any more. Delete the line and the name in DNS"))
        try:
            late = dt.date.fromisoformat(row.get("next_look", "")) < today
        except ValueError:
            out.append(("INCOMPLETE", address, "has no date for the next look"))
            continue
        if late:
            out.append(("LATE", address, f"should have been looked at on {row['next_look']}"))
    order = ("NEW", "INCOMPLETE", "LATE", "GONE")
    return sorted(out, key=lambda f: (order.index(f[0]), f[1]))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("agreed")
    parser.add_argument("found")
    parser.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    args = parser.parse_args()
    try:
        agreed, found = read(args.agreed), read(args.found)
        if not found:
            raise ValueError(f"{args.found} has no addresses, so nothing was compared")
    except (OSError, ValueError, UnicodeDecodeError) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    result = compare(agreed, found, args.today)
    for kind, address, text in result:
        print(f"{kind:<11}{address:<36} {text}")
    print(f"\n{len(found)} answer, {len(agreed)} are agreed, {sum(r[0] == 'NEW' for r in result)} are new")
    return 1 if result else 0


if __name__ == "__main__":
    sys.exit(main())
