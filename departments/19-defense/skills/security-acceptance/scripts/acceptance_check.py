#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Check that each security promise in acceptance.json has a proof that is still valid.

    python acceptance_check.py acceptance.json --root .
    python acceptance_check.py acceptance.json --root . --today 2027-01-21

Kinds of proof:
  test       where = file of the test, seen_red = the day on which it failed without the protection
  query      where = the command or file, date, valid_days (default 30)
  trial      where = what was done, date, valid_days (default 365)
  accepted   where = the reason, by = a name, until = a date

It reads files and does not run the tests. Your pipeline does that.
Exit codes: 0 every line is proven or accepted, 1 something is open, 2 could not run.
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

DEFAULT_DAYS = {"query": 30, "trial": 365}
VAGUE = ("best practice", "state of the art", "secure enough", "industry standard", "appropriate")


def day(text):
    try:
        return dt.date.fromisoformat(str(text))
    except ValueError:
        return None


def check_line(line, root, today):
    """Return (state, list of problems). State is proven, accepted or open."""
    problems, proof = [], line.get("proof") or {}
    promise, kind, where = str(line.get("promise") or ""), proof.get("kind"), str(proof.get("where") or "").strip()
    if len(promise.split()) < 5:
        problems.append("the promise is missing or too short to be wrong")
    if any(word in promise.lower() for word in VAGUE):
        problems.append("the promise cannot be wrong, so nobody can prove it. Say who does what and gets which answer")
    if not str(line.get("owner") or "").strip():
        problems.append("has no owner")
    if kind not in ("test", "query", "trial", "accepted"):
        return "open", problems + ["has no proof of a known kind"]
    if not where:
        problems.append("the proof does not say where or what")
    if kind == "test":
        if where and not (Path(root) / where.split("::")[0]).is_file():
            problems.append(f"the test {where} does not exist")
        seen = day(proof.get("seen_red"))
        if not seen or seen > today:
            problems.append("nobody has seen this test fail. Switch the protection off once, and write the day into seen_red")
    elif kind in DEFAULT_DAYS:
        done, valid = day(proof.get("date")), int(proof.get("valid_days", DEFAULT_DAYS[kind]))
        if not done or done > today:
            problems.append("has no valid date")
        elif (today - done).days > valid:
            problems.append(f"the proof is {(today - done).days} days old, and {valid} are allowed. Do it again")
    else:
        until = day(proof.get("until"))
        if not str(proof.get("by") or "").strip():
            problems.append("nobody has accepted this by name")
        if not until:
            problems.append("is accepted without an end date")
        elif until < today:
            problems.append(f"was accepted until {until}, and is open now")
        elif (until - today).days > 366:
            problems.append("is accepted for more than a year. Choose an earlier date")
    return ("open" if problems else "accepted" if kind == "accepted" else "proven"), problems


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file")
    parser.add_argument("--root", default=".", help="folder in which the test files are")
    parser.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.file).read_text(encoding="utf-8-sig"))
        lines = data["lines"]
        if not isinstance(lines, list) or not lines or not all(isinstance(line, dict) for line in lines):
            raise ValueError("there are no lines, so nothing was checked")
        ids = [line.get("id") for line in lines]
        if None in ids or len(set(ids)) != len(ids):
            raise ValueError("each line needs its own id")
        results = [(line, *check_line(line, args.root, args.today)) for line in lines]
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Could not run: {type(error).__name__}: {error}", file=sys.stderr)
        return 2
    for line, state, problems in results:
        for problem in problems:
            print(f"OPEN      {line['id']:<6}{problem}")
    for line, state, _ in results:
        if state == "accepted":
            print(f"ACCEPTED  {line['id']:<6}until {line['proof']['until']} by {line['proof']['by']}: {line['promise']}")
    counts = {name: sum(state == name for _, state, _ in results) for name in ("proven", "accepted", "open")}
    print(f"\n{counts['proven']} proven, {counts['accepted']} accepted, {counts['open']} open, of {len(results)}")
    if data.get("not_looked_at"):
        print("Not looked at: " + ", ".join(map(str, data["not_looked_at"])))
    return 1 if counts["open"] else 0


if __name__ == "__main__":
    sys.exit(main())
