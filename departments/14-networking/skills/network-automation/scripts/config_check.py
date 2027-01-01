#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Check stored network configurations against a few rules. It only reads files.

    python config_check.py rules.json configs/
    python config_check.py rules.json configs/sw-01.cfg --details

rules.json:
    {
      "must":       ["ntp server 10.20.99.5"],
      "forbidden":  ["transport input telnet"],
      "interfaces": [{"if_contains": "switchport mode access", "unless_contains": "description UPLINK",
                      "must": ["spanning-tree bpduguard enable"], "forbidden": []}],
      "exceptions": {"sw-07.cfg": ["transport input telnet"]}
    }
A rule fits when a line begins with its text. Spaces do not matter. "re:" before a text makes it a regular expression.
Works for configurations with blocks that are indented (Cisco IOS, NX-OS, Arista EOS and similar).
It looks for secrets too, and names only the line number, never the secret.

Exit codes: 0 all fine, 1 findings, 2 could not run, 3 some files could not be read.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

SECRETS = re.compile(r"(?i)\b(?:password|secret|key-string|community|pre-shared-key|psk)\b(?:\s+\d)?\s+(?!<|\*|REMOVED|encrypted\s*$)(\S{4,})")


def clean(line):
    return " ".join(line.split())


def fits(rule, line):
    if rule.startswith("re:"):
        return re.search(rule[3:], line) is not None
    rule = clean(rule)
    return line == rule or line.startswith(rule + " ")


def read_blocks(text):
    """Return (all lines, {interface name: its lines})."""
    lines, blocks, current = [], {}, None
    for raw in text.splitlines():
        line = clean(raw)
        if not line or line.startswith("!"):
            if raw.strip() == "!":
                current = None
            continue
        if not raw[:1].isspace():
            current = line[10:] if line.lower().startswith("interface ") else None
            if current is not None:
                blocks[current] = []
        elif current is not None:
            blocks[current].append(line)
        lines.append(line)
    return lines, blocks


def check(text, rules, allowed=()):
    """Return a list of (rule, place)."""
    lines, blocks = read_blocks(text)
    found = [(f"missing: {rule}", "") for rule in rules.get("must", []) if rule not in allowed and not any(fits(rule, line) for line in lines)]
    found += [(f"forbidden: {rule}", "") for rule in rules.get("forbidden", []) if rule not in allowed and any(fits(rule, line) for line in lines)]
    for group in rules.get("interfaces", []):
        for name, block in blocks.items():
            if not any(fits(group["if_contains"], line) for line in block):
                continue
            if group.get("unless_contains") and any(fits(group["unless_contains"], line) for line in block):
                continue
            found += [(f"interface, missing: {rule}", name) for rule in group.get("must", []) if rule not in allowed and not any(fits(rule, line) for line in block)]
            found += [(f"interface, forbidden: {rule}", name) for rule in group.get("forbidden", []) if rule not in allowed and any(fits(rule, line) for line in block)]
    return found


def secrets(text):
    return [number for number, line in enumerate(text.splitlines(), 1) if SECRETS.search(line)]


def check_rules(rules):
    if not isinstance(rules, dict) or not any(rules.get(k) for k in ("must", "forbidden", "interfaces")):
        raise ValueError("the rules need must, forbidden or interfaces")
    texts = [*rules.get("must", []), *rules.get("forbidden", [])]
    for group in rules.get("interfaces", []):
        if "if_contains" not in group:
            raise ValueError("each group of interfaces needs if_contains")
        texts += [group["if_contains"], *group.get("must", []), *group.get("forbidden", [])]
    for text in texts:
        if text.startswith("re:"):
            re.compile(text[3:])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("rules")
    parser.add_argument("configs", help="a file, or a folder with one file for each device")
    parser.add_argument("--details", action="store_true", help="name every interface")
    args = parser.parse_args()
    try:
        rules = json.loads(Path(args.rules).read_text(encoding="utf-8"))
        check_rules(rules)
        place = Path(args.configs)
        files = [place] if place.is_file() else sorted(p for p in place.rglob("*") if p.is_file() and ".git" not in p.parts)
        if not files:
            raise ValueError(f"no files in {place}")
    except (OSError, ValueError, re.error) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    good, unread, total = 0, [], Counter()
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            unread.append(path.name)
            continue
        if not text.strip():
            unread.append(path.name)
            continue
        found = check(text, rules, rules.get("exceptions", {}).get(path.name, ()))
        hidden = secrets(text)
        if not found and not hidden:
            good += 1
            continue
        print(path.name)
        counts = Counter(rule for rule, _ in found)
        total.update(counts.keys())
        for rule, number in counts.items():
            places = [name for r, name in found if r == rule and name]
            tail = f"  ({', '.join(places)})" if args.details and places else f"  ({number} interfaces)" if places else ""
            print(f"  {rule}{tail}")
        if hidden:
            total["secret in the file"] += 1
            print(f"  secret in line {', '.join(map(str, hidden[:5]))}{' and more' if len(hidden) > 5 else ''}. Remove it before storing")
    print(f"\n{len(files)} files, {good} fine, {len(files) - good - len(unread)} with findings" + (f", {len(unread)} NOT READ: {', '.join(unread[:10])}" if unread else ""))
    for rule, number in total.most_common():
        print(f"  {number:4} devices  {rule}")
    return 1 if total else 3 if unread else 0


if __name__ == "__main__":
    sys.exit(main())
