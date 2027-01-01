#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Keep a list of evidence files with checksums, in which each line protects the one before.

    python3 evidence_log.py add case-042/ --who "L. Meyer" --source "srv-web-3, snapshot snap-0a1b"
    python3 evidence_log.py verify case-042/
    python3 evidence_log.py show case-042/

It reads the files and never changes them. It writes only evidence-log.jsonl into the folder.
Write the last value into a notebook or send it to a second person: only then a completely
new list would be noticed. It proves that nothing was changed since "add", and not what was before.

Exit codes: 0 fine, 1 something was changed, is missing or new, 2 could not run.
"""
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

LOG = "evidence-log.jsonl"
START = "0" * 64


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as file:
        while block := file.read(1 << 20):
            digest.update(block)
    return digest.hexdigest()


def seal(entry, before):
    """Return the value of a line: it depends on its content and on the line before."""
    content = {k: v for k, v in entry.items() if k != "seal"}
    return hashlib.sha256((before + json.dumps(content, sort_keys=True, ensure_ascii=False)).encode("utf-8")).hexdigest()


def read_log(folder):
    path = Path(folder) / LOG
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def files_in(folder):
    return {p.relative_to(folder).as_posix(): p for p in sorted(Path(folder).rglob("*")) if p.is_file() and not p.is_symlink() and p != Path(folder) / LOG}


def add(folder, who, source, now=None):
    """Add all files that are not in the list yet. Return the new lines."""
    entries = read_log(folder)
    known, before, new = {e["file"] for e in entries}, entries[-1]["seal"] if entries else START, []
    for name, path in files_in(folder).items():
        if name in known:
            continue
        entry = {"file": name, "sha256": sha256(path), "bytes": path.stat().st_size, "who": who, "source": source,
                 "added_utc": (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ")}
        entry["seal"] = before = seal(entry, before)
        new.append(entry)
    if new:
        with open(Path(folder) / LOG, "a", encoding="utf-8", newline="\n") as file:
            file.writelines(json.dumps(e, ensure_ascii=False) + "\n" for e in new)
    return new


def verify(folder):
    """Return a list of problems."""
    problems, before, present, seen = [], START, files_in(folder), set()
    for number, entry in enumerate(read_log(folder), 1):
        if entry.get("seal") != seal(entry, before):
            problems.append(f"line {number} of the list was changed, or a line before it is missing")
        before = entry.get("seal", "")
        name = entry.get("file", "?")
        seen.add(name)
        if name not in present:
            problems.append(f"missing   {name}")
        elif present[name].stat().st_size != entry.get("bytes") or sha256(present[name]) != entry.get("sha256"):
            problems.append(f"changed   {name}")
    problems += [f"not in the list   {name}" for name in present if name not in seen]
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("add", "verify", "show"))
    parser.add_argument("folder")
    parser.add_argument("--who", help="name of the person who collected it")
    parser.add_argument("--source", help="where it comes from")
    args = parser.parse_args()
    if not Path(args.folder).is_dir():
        print(f"Could not run: {args.folder} is not a folder", file=sys.stderr)
        return 2
    if args.command == "add" and not (args.who and args.source):
        parser.error("add needs --who and --source")
    try:
        if args.command == "add":
            new = add(args.folder, args.who, args.source)
            entries = read_log(args.folder)
            print(f"{len(new)} files added." + (f" Last value: {entries[-1]['seal']}" if entries else ""))
            return 0
        entries = read_log(args.folder)
        if not entries:
            print("Could not run: there is no list yet. Begin with: add", file=sys.stderr)
            return 2
        if args.command == "show":
            for e in entries:
                print(f"{e['added_utc']}  {e['sha256'][:16]}...  {e['bytes']:>14,}  {e['file']}  ({e['who']}; {e['source']})")
            return 0
        problems = verify(args.folder)
    except (OSError, ValueError, KeyError) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    for problem in problems:
        print(problem)
    if not problems:
        print(f"{len(entries)} files unchanged. The list is complete. Last value: {entries[-1]['seal']}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
