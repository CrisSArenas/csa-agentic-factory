#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Compare the same summary from the old and the new platform. It only reads.

    python compare_results.py old.csv new.csv
    python compare_results.py old.csv new.csv --tolerance sum_margin=0.01 --tolerance avg_price=0.1%
    python compare_results.py old.csv new.csv --accepted accepted.csv

Both files have one row for each number, with these columns (capital letters do not matter):

    table,slice,metric,value
    orders,2026-11-30,rows,90412
    orders,2026-11-30,sum_amount,5120334.10

accepted.csv lists differences that the owner has accepted. `difference` is new minus old. If the
difference changes later, it is reported again:

    table,slice,metric,difference,reason
    orders,2026-11-30,sum_tax,-0.02,"Old system rounds each row, signed by finance on 3 December"

Exit codes: 0 all equal, close or accepted, 1 differences, 2 could not run, 3 nothing differs, but
some numbers exist on one side only.
"""
import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation, getcontext

getcontext().prec = 100  # warehouses keep up to 76 digits, and the default of 28 would hide differences
KEY = ("table", "slice", "metric")
EMPTY = {"", "null", "none", "\\n"}
ORDER = ("DIFFERENT", "ONLY OLD", "ONLY NEW", "ACCEPTED", "CLOSE", "SAME")


class CannotRun(Exception):
    """A problem with the input. The comparison would not mean anything."""


def read_csv(path, columns):
    """Return the rows as dictionaries with small column names."""
    try:
        with open(path, newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            names = [(name or "").strip().lower() for name in reader.fieldnames or []]
            missing = [column for column in columns if column not in names]
            if missing:
                raise CannotRun(f"{path}: column {', '.join(missing)} is missing")
            reader.fieldnames = names
            rows = []
            for row in reader:
                if None in row or any(row[column] is None for column in columns):
                    raise CannotRun(f"{path}: line {reader.line_num} does not have the right number of columns")
                rows.append({column: row[column].strip() for column in columns})
            return rows
    except (OSError, UnicodeDecodeError, csv.Error) as error:
        raise CannotRun(f"{path}: {error}") from error


def by_key(rows, path, column):
    """Return {(table, slice, metric): value}. Names of tables and metrics ignore capital letters."""
    result = {}
    for row in rows:
        key = (row["table"].lower(), row["slice"], row["metric"].lower())
        if key in result:
            raise CannotRun(f"{path}: {' / '.join(key)} is there twice")
        result[key] = row[column]
    return result


def number(text):
    """Return a Decimal, or None if the text is not a normal number."""
    try:
        value = Decimal(text)
    except InvalidOperation:
        return None
    return value if value.is_finite() else None


def read_tolerance(text):
    """'sum_margin=0.01' is absolute, and 'avg_price=0.1%' is relative to the old value."""
    metric, _, limit = text.partition("=")
    value = number(limit.strip().rstrip("%"))
    if not metric.strip() or value is None or value < 0:
        raise CannotRun(f"tolerance '{text}' must look like metric=0.01 or metric=0.1%")
    return metric.strip().lower(), (value, limit.strip().endswith("%"))


def compare_value(old, new, tolerance=None):
    """Return (status, difference). The difference is None when a side is not a number."""
    old_empty, new_empty = old.lower() in EMPTY, new.lower() in EMPTY
    if old_empty or new_empty:
        return ("SAME" if old_empty and new_empty else "DIFFERENT"), None
    old_number, new_number = number(old), number(new)
    if old_number is None or new_number is None:
        return ("SAME" if old == new else "DIFFERENT"), None
    difference = new_number - old_number
    if difference == 0:
        return "SAME", difference
    if tolerance:
        limit, relative = tolerance
        allowed = abs(old_number) * limit / 100 if relative else limit
        if abs(difference) <= allowed:
            return "CLOSE", difference
    return "DIFFERENT", difference


def compare(old, new, tolerances=None, accepted=None):
    """Return a list of (status, key, old, new, difference)."""
    tolerances, accepted, result = tolerances or {}, accepted or {}, []
    for key in sorted(set(old) | set(new)):
        if key not in new:
            result.append(("ONLY OLD", key, old[key], "", None))
        elif key not in old:
            result.append(("ONLY NEW", key, "", new[key], None))
        else:
            status, difference = compare_value(old[key], new[key], tolerances.get(key[2]))
            if status == "DIFFERENT" and difference is not None and number(accepted.get(key, "")) == difference:
                status = "ACCEPTED"
            result.append((status, key, old[key], new[key], difference))
    return result


def exit_code(result):
    found = {row[0] for row in result}
    if "DIFFERENT" in found:
        return 1
    return 3 if found & {"ONLY OLD", "ONLY NEW"} else 0


def report(result, show):
    """Return the lines to print: first what needs work, then a count."""
    lines = []
    open_rows = [row for row in result if row[0] in ("DIFFERENT", "ONLY OLD", "ONLY NEW")]
    for status, key, old, new, difference in sorted(open_rows, key=lambda row: ORDER.index(row[0]))[:show]:
        change = "" if difference is None else f"  difference {difference}"
        lines.append(f"{status:<10} {' / '.join(key)}  old {old or '-'}  new {new or '-'}{change}")
    if len(open_rows) > show:
        lines.append(f"... and {len(open_rows) - show} more. Use --show to see them")
    counts = {status: sum(1 for row in result if row[0] == status) for status in ORDER}
    lines.append(f"{len(result)} numbers: " + ", ".join(f"{count} {status.lower()}" for status, count in counts.items()))
    return lines


def main(arguments=None):
    parser = argparse.ArgumentParser(description="Compare summaries of the old and the new platform.")
    parser.add_argument("old")
    parser.add_argument("new")
    parser.add_argument("--tolerance", action="append", default=[], metavar="METRIC=LIMIT")
    parser.add_argument("--accepted", help="CSV with differences that the owner has accepted")
    parser.add_argument("--show", type=int, default=50, help="how many open differences to print")
    options = parser.parse_args(arguments)
    try:
        tolerances = dict(read_tolerance(text) for text in options.tolerance)
        old = by_key(read_csv(options.old, KEY + ("value",)), options.old, "value")
        new = by_key(read_csv(options.new, KEY + ("value",)), options.new, "value")
        for path, side in ((options.old, old), (options.new, new)):
            if not side:
                raise CannotRun(f"{path}: has no rows, so nothing was compared")
        accepted = {}
        if options.accepted:
            rows = read_csv(options.accepted, KEY + ("difference", "reason"))
            if any(not row["reason"] or number(row["difference"]) is None for row in rows):
                raise CannotRun(f"{options.accepted}: every row needs a number as difference, and a reason")
            accepted = by_key(rows, options.accepted, "difference")
        unknown = set(tolerances) - {key[2] for key in old}
        if unknown:
            raise CannotRun(f"tolerance for a metric that does not exist: {', '.join(sorted(unknown))}")
    except CannotRun as error:
        print(f"Could not run. {error}", file=sys.stderr)
        return 2
    result = compare(old, new, tolerances, accepted)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    print("\n".join(report(result, options.show)))
    return exit_code(result)


if __name__ == "__main__":
    sys.exit(main())
