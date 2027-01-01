# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
"""Load one day of sales. Running the same day twice gives the same result."""
import csv
import sqlite3
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).parent


def prepare(db):
    db.execute("""create table if not exists daily_sales (
        sale_date text, store text, orders integer, amount_cents integer,
        primary key (sale_date, store))""")
    db.execute("create table if not exists rejected (sale_date text, order_id text, reason text)")


def read_day(path, day):
    with open(path, newline="", encoding="utf-8") as file:
        return [row for row in csv.DictReader(file) if row["sale_date"] == day]


def problem_with(row, seen):
    """Return why a row cannot be used, or None when it is fine."""
    if row["order_id"] in seen:
        return "repeated order"
    if not row["store"]:
        return "missing store"
    try:
        amount = Decimal(row["amount_usd"])
    except InvalidOperation:
        return "amount is not a number"
    if not amount.is_finite():
        return "amount is not a number"
    return "negative amount" if amount < 0 else None


def load(db, rows, day):
    """Replace one day completely. Returns (rows used, rows rejected)."""
    if not rows:
        raise ValueError(f"no rows for {day}. Nothing was changed")
    seen, totals, rejected = set(), {}, []
    for row in rows:
        reason = problem_with(row, seen)
        if reason:
            rejected.append((day, row["order_id"], reason))
            continue
        seen.add(row["order_id"])
        orders, cents = totals.get(row["store"], (0, 0))
        totals[row["store"]] = (orders + 1, cents + int((Decimal(row["amount_usd"]) * 100).to_integral_value()))
    used = sum(orders for orders, _ in totals.values())
    if used + len(rejected) != len(rows):
        raise RuntimeError("rows in do not match rows used plus rows rejected")
    with db:  # one transaction: all of it, or nothing
        db.execute("delete from daily_sales where sale_date = ?", (day,))
        db.execute("delete from rejected where sale_date = ?", (day,))
        db.executemany("insert into daily_sales values (?, ?, ?, ?)",
                       [(day, store, orders, cents) for store, (orders, cents) in totals.items()])
        db.executemany("insert into rejected values (?, ?, ?)", rejected)
    return used, len(rejected)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Use: python pipeline.py 2026-05-01")
    database = sqlite3.connect(":memory:")
    prepare(database)
    used, rejected = load(database, read_day(HERE / "sales.csv", sys.argv[1]), sys.argv[1])
    print(f"{used} rows used, {rejected} rejected")
    for line in database.execute("select store, orders, amount_cents from daily_sales order by store"):
        print(f"{line[0]}: {line[1]} orders, {line[2] / 100:.2f} USD")
    for line in database.execute("select order_id, reason from rejected"):
        print(f"rejected {line[0]}: {line[1]}")
