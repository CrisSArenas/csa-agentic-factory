#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Is the consumer catching up or falling behind? Compares two saved outputs. It only reads.

    kafka-consumer-groups.sh --bootstrap-server HOST:9092 --describe --group G > one.txt
    (wait some minutes)
    kafka-consumer-groups.sh --bootstrap-server HOST:9092 --describe --group G > two.txt
    python lag_compare.py one.txt two.txt --minutes 5

Exit codes: 0 healthy, 1 problems found, 2 could not run, 3 some partitions are missing in one file.
"""
import argparse
import sys
from pathlib import Path


def read_table(text):
    """{(group, topic, partition): (committed offset or None, end offset, has a member)}"""
    rows, head = {}, None
    for line in text.splitlines():
        words = line.split()
        if "TOPIC" in words and "LOG-END-OFFSET" in words:
            head = words
            continue
        if not head or len(words) < len(head) - 3 or not words:
            continue
        row = dict(zip(head, words))
        try:
            key = (row.get("GROUP", ""), row["TOPIC"], int(row["PARTITION"]))
            done = None if row["CURRENT-OFFSET"] == "-" else int(row["CURRENT-OFFSET"])
            rows[key] = (done, int(row["LOG-END-OFFSET"]), row.get("CONSUMER-ID", "-") != "-")
        except (KeyError, ValueError):
            continue
    return rows


def compare(one, two, minutes):
    """Return (rows, findings). A row: key, lag before, lag now, written per minute, read per minute."""
    rows, found = [], []
    for key in sorted(one.keys() & two.keys()):
        (done1, end1, _), (done2, end2, member) = one[key], two[key]
        name = f"{key[1]}-{key[2]}"
        if done2 is None:
            found.append(f"{name}: nothing was ever committed. auto.offset.reset decides where it starts")
            continue
        start = done1 if done1 is not None else done2
        lag1, lag2, written, read = end1 - start, end2 - done2, (end2 - end1) / minutes, (done2 - start) / minutes
        rows.append((key, lag1, lag2, written, read))
        if not member:
            found.append(f"{name}: no consumer owns this partition")
        elif read < 0:
            found.append(f"{name}: the committed offset went back. Someone reset it, or records are read again")
        elif lag2 > 0 and read == 0:
            found.append(f"{name}: {lag2} records wait and nothing was committed. Stuck record, long transaction or hanging consumer")
        elif lag2 > lag1 and written > read:
            found.append(f"{name}: falling behind by {written - read:.0f} records per minute")
    written = sum(r[3] for r in rows)
    busiest = max(rows, key=lambda r: r[3], default=None)
    if busiest and len(rows) >= 4 and written > 0 and busiest[3] > 3 * written / len(rows):
        found.append(f"{busiest[0][1]}-{busiest[0][2]}: gets {busiest[3] / written:.0%} of all new records. Look for a hot key")
    return rows, found


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compare two outputs of kafka-consumer-groups. Reads files only.")
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("--minutes", type=float, required=True, help="time between the two outputs")
    args = parser.parse_args(argv)
    try:
        one, two = (read_table(Path(p).read_text(encoding="utf-8")) for p in (args.before, args.after))
    except (OSError, UnicodeDecodeError) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    if not one or not two or args.minutes <= 0:
        print("Could not run: needs two outputs of --describe and a time above 0", file=sys.stderr)
        return 2
    rows, found = compare(one, two, args.minutes)
    print(f"{'partition':<32} {'lag before':>10} {'lag now':>10} {'written/min':>12} {'read/min':>10}  empty in")
    for key, lag1, lag2, written, read in rows:
        left = "-" if lag2 <= 0 else f"{lag2 / (read - written):.0f} min" if read > written else "never"
        print(f"{key[1] + '-' + str(key[2]):<32} {lag1:>10} {lag2:>10} {written:>12.0f} {read:>10.0f}  {left}")
    for text in found:
        print(text)
    missing = one.keys() ^ two.keys()
    if missing:
        print(f"{len(missing)} partitions are only in one of the files: " + ", ".join(f"{k[1]}-{k[2]}" for k in sorted(missing)))
    return 1 if found else 3 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
