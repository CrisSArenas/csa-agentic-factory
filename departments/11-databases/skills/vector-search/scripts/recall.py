#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Recall@k from two files of ids. It only reads files, and needs no database.

    python recall.py --truth exact.csv --found index.csv --k 10
    python recall.py --truth exact.csv --found index.csv --k 10 --min 0.95 --groups groups.csv
    python recall.py --truth rated.jsonl --found index.csv --k 10 --rated

Two questions, two kinds of truth:
  default   Does the index find what an exact search finds? Truth = the exact search.
            The first k ids of the truth count.
  --rated   Do users get the good documents? Truth = ids that people rated as good.
            All ids of the truth count, also when there are more than k.

Files (UTF-8), best hit first:
  .csv      a header with the columns query and id. An optional column rank sets the order
  .jsonl    one line for each query: {"query": "q1", "ids": ["a", "b"]}
  groups    a .csv with the columns query and group, for example small and large tenants

A query without any found id counts as 0. It is never left out.
Exit codes: 0 fine, 1 recall is below --min, 2 could not run, 3 some queries could not be measured.
"""
import argparse
import csv
import json
import sys
from pathlib import Path


class BadInput(Exception):
    pass


def read_csv(path, needed):
    with open(path, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        missing = [name for name in needed if name not in (reader.fieldnames or [])]
        if missing:
            raise BadInput(f"{path}: the header has no column {' and '.join(missing)}")
        rows = []
        for row in reader:
            if any(not (row[name] or "").strip() for name in needed):
                raise BadInput(f"{path}, line {reader.line_num}: empty {' or '.join(needed)}")
            rows.append(row)
        return rows


def read_ids(path):
    """Return {query: [ids, best first, each once]}."""
    result = {}
    if Path(path).suffix.lower() == ".jsonl":
        lines = Path(path).read_text(encoding="utf-8-sig").splitlines()
        for number, line in enumerate(lines, 1):
            if not line.strip():
                continue
            try:
                entry = json.loads(line)
                query, ids = str(entry["query"]), entry["ids"]
            except (ValueError, KeyError, TypeError):
                raise BadInput(f'{path}, line {number}: needs {{"query": ..., "ids": [...]}}')
            if not isinstance(ids, list):
                raise BadInput(f"{path}, line {number}: ids must be a list")
            if query in result:
                raise BadInput(f"{path}, line {number}: query {query} is there twice")
            result[query] = [str(i) for i in ids]
    else:
        rows = read_csv(path, ("query", "id"))
        if rows and "rank" in rows[0]:
            try:
                rows.sort(key=lambda row: float(row["rank"]))
            except (TypeError, ValueError):
                raise BadInput(f"{path}: every rank must be a number")
        for row in rows:
            result.setdefault(row["query"].strip(), []).append(row["id"].strip())
    return {query: list(dict.fromkeys(ids)) for query, ids in result.items()}


def recall(truth, found, k, rated=False):
    """Share of the wanted ids that are in the first k found ids. None if nothing is wanted."""
    wanted = set(truth if rated else truth[:k])
    if not wanted:
        return None
    return len(wanted & set(found[:k])) / len(wanted)


def measure(truth, found, k, rated=False):
    """Return ({query: recall}, [queries that cannot be measured])."""
    values = {query: recall(ids, found.get(query, []), k, rated) for query, ids in truth.items()}
    unknown = [q for q, value in values.items() if value is None] + [q for q in found if q not in truth]
    return {q: value for q, value in values.items() if value is not None}, sorted(unknown)


def mean(numbers):
    return sum(numbers) / len(numbers)


def report(values, unknown, truth, found, k, rated=False, groups=None, worst=5):
    wanted = {q: len(truth[q]) if rated else min(k, len(truth[q])) for q in values}
    short = [q for q in values if len(found.get(q, [])) < min(k, wanted[q])]
    lines = [f"recall@{k}: {mean(values.values()):.3f}  over {len(values)} queries",
             f"perfect: {sum(v == 1 for v in values.values())}, zero: {sum(v == 0 for v in values.values())}, "
             f"too few results: {len(short)}"]
    if rated and any(n > k for n in wanted.values()):
        lines.append(f"note: {sum(n > k for n in wanted.values())} queries have more than {k} good ids, so they cannot reach 1.0")
    if groups is not None:
        parts = {}
        for query, value in values.items():
            parts.setdefault(groups.get(query, "(no group)"), []).append(value)
        lines += [f"  {name}: {mean(parts[name]):.3f}  over {len(parts[name])} queries" for name in sorted(parts)]
    low = sorted((value, query) for query, value in values.items() if value < 1)[:worst]
    if low:
        lines.append("lowest: " + ", ".join(f"{query} ({value:.2f})" for value, query in low))
    if unknown:
        lines.append(f"NOT MEASURED: {len(unknown)} queries without a truth: {', '.join(unknown[:worst])}")
    return lines


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--truth", required=True, help="ids that should be found")
    parser.add_argument("--found", required=True, help="ids that were found")
    parser.add_argument("--k", type=int, default=10)
    parser.add_argument("--min", type=float, help="lowest accepted recall, from 0 to 1. Also checked for each group")
    parser.add_argument("--rated", action="store_true", help="the truth is a list of good ids, not an exact search")
    parser.add_argument("--groups", help="csv with the columns query and group")
    args = parser.parse_args(argv)
    try:
        if args.k < 1 or (args.min is not None and not 0 <= args.min <= 1):
            raise BadInput("--k must be 1 or more, and --min between 0 and 1")
        truth, found = read_ids(args.truth), read_ids(args.found)
        groups = None
        if args.groups:
            groups = {row["query"].strip(): row["group"].strip() for row in read_csv(args.groups, ("query", "group"))}
        values, unknown = measure(truth, found, args.k, args.rated)
        if not values:
            raise BadInput("no query with a truth. Nothing was measured")
    except (BadInput, OSError, UnicodeDecodeError, csv.Error) as error:
        print(f"COULD NOT RUN: {error}", file=sys.stderr)
        return 2
    print("\n".join(report(values, unknown, truth, found, args.k, args.rated, groups)))
    if args.min is not None:
        parts = {"all queries": list(values.values())}
        for query, value in values.items() if groups is not None else ():
            parts.setdefault(f"group {groups.get(query, '(no group)')}", []).append(value)
        low = [name for name, numbers in parts.items() if mean(numbers) < args.min]
        if low:
            print(f"BELOW {args.min}: {', '.join(low)}")
            return 1
    return 3 if unknown else 0


if __name__ == "__main__":
    sys.exit(main())
