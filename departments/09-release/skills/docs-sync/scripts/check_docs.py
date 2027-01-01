#!/usr/bin/env python3
"""Find broken links inside Markdown files, and old words that should be gone.

Part of CSA Agentic Factory by Cristian Arenas. Copyright 2026. Apache-2.0.
https://github.com/CrisSArenas/csa-agentic-factory

    python check_docs.py docs README.md
    python check_docs.py docs --gone "--old-flag" --gone "OLD_SETTING"

Only reads files. Does not open addresses on the internet.
Exit code 0: nothing found. 1: something found. 2: wrong call.
"""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?[^)]*\)")
FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*$")


def prose(text):
    """Yield (line number, line) without code blocks."""
    inside = None
    for number, line in enumerate(text.splitlines(), 1):
        mark = FENCE.match(line)
        if mark:
            inside = None if inside == mark.group(1) else inside or mark.group(1)
            continue
        if not inside:
            yield number, line


def anchors(text):
    """Names of the headings in the way GitHub builds them."""
    found, seen = set(), {}
    for _, line in prose(text):
        match = HEADING.match(line)
        if match:
            title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", match.group(1)).lower()
            name = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
            count = seen.get(name, 0)
            seen[name] = count + 1
            found.add(name if count == 0 else f"{name}-{count}")
    return found


def check_file(path, gone=()):
    text = path.read_text(encoding="utf-8")
    problems = []
    for number, line in enumerate(text.splitlines(), 1):
        for word in gone:
            if word in line:
                problems.append((number, f"old word: {word}"))
    for number, line in prose(text):
        for target in LINK.findall(re.sub(r"`[^`]*`", "", line)):
            if re.match(r"[a-z][a-z0-9+.-]*:|//|/", target, re.I):
                continue
            name, _, anchor = unquote(target).partition("#")
            goal = (path.parent / name) if name else path
            if not goal.exists():
                problems.append((number, f"missing file: {target}"))
            elif anchor and goal.suffix == ".md" and anchor.lower() not in anchors(goal.read_text(encoding="utf-8")):
                problems.append((number, f"missing heading: {target}"))
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check links and old words in Markdown files.")
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--gone", action="append", default=[], help="a word that should not appear any more")
    args = parser.parse_args(argv)
    files = []
    for path in args.paths:
        if not path.exists():
            print(f"ERROR  {path} does not exist", file=sys.stderr)
            return 2
        files += sorted(path.rglob("*.md")) if path.is_dir() else [path]
    count = 0
    for path in files:
        for number, message in check_file(path, args.gone):
            print(f"{path.as_posix()}:{number}  {message}")
            count += 1
    print(f"{len(files)} files, {count} problems")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
