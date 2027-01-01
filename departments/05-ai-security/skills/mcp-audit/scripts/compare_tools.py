#!/usr/bin/env python3
"""Compare two saved MCP tool lists and show every difference.

Part of CSA Agentic Factory by Cristian Arenas. Copyright 2026. Apache-2.0.
https://github.com/CrisSArenas/csa-agentic-factory

Input: the JSON answer of tools/list, its "result", or only the list of tools.
Exit code: 0 the same, 1 different, 2 could not compare.
"""
import argparse
import json
import sys

HIDDEN = [(0x200B, 0x200F), (0x202A, 0x202E), (0x2060, 0x2069), (0xFEFF, 0xFEFF), (0xE0000, 0xE007F)]


def load(path):
    """Return {tool name: tool}."""
    with open(path, encoding="utf-8-sig") as source:
        data = json.load(source)
    for key in ("result", "tools"):
        if isinstance(data, dict) and key in data:
            data = data[key]
    if not isinstance(data, list) or not all(isinstance(t, dict) and isinstance(t.get("name"), str) for t in data):
        raise ValueError(f"{path}: no list of tools with names")
    names = [tool["name"] for tool in data]
    twice = sorted({name for name in names if names.count(name) > 1})
    if twice:
        raise ValueError(f"{path}: the same name twice: {', '.join(twice)}")
    return {tool["name"]: tool for tool in data}


def hidden(text):
    return any(low <= ord(sign) <= high for sign in text for low, high in HIDDEN)


def parameters(tool):
    schema = tool.get("inputSchema") or {}
    return (schema.get("properties") or {}), set(schema.get("required") or [])


def differences(old, new):
    """Return the lines that describe what changed in one tool."""
    lines = []
    old_params, old_required = parameters(old)
    new_params, new_required = parameters(new)
    lines += [f"new parameter: {name}" for name in sorted(set(new_params) - set(old_params))]
    lines += [f"parameter gone: {name}" for name in sorted(set(old_params) - set(new_params))]
    lines += [f"now required: {name}" for name in sorted((new_required - old_required) & set(old_params))]
    lines += [f"parameter changed: {name}: {json.dumps(old_params[name], sort_keys=True)} -> "
              f"{json.dumps(new_params[name], sort_keys=True)}"
              for name in sorted(set(old_params) & set(new_params)) if old_params[name] != new_params[name]]
    for key in sorted((set(old) | set(new)) - {"inputSchema"}):
        if old.get(key) != new.get(key):
            lines.append(f"{key}: {old.get(key)!r} -> {new.get(key)!r}")
    if not lines and old.get("inputSchema") != new.get("inputSchema"):
        lines.append("inputSchema changed")
    return lines


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compare two saved MCP tool lists.")
    parser.add_argument("approved")
    parser.add_argument("today")
    args = parser.parse_args(argv)
    try:
        old, new = load(args.approved), load(args.today)
    except (OSError, ValueError) as error:
        print(f"ERROR {error}", file=sys.stderr)
        return 2
    count = 0
    for name in sorted(set(old) | set(new)):
        if name not in old:
            count += 1
            print(f"NEW      {name}\n   description: {new[name].get('description')!r}")
        elif name not in new:
            count += 1
            print(f"GONE     {name}")
        else:
            lines = differences(old[name], new[name])
            if lines:
                count += 1
                print(f"CHANGED  {name}")
                for line in lines:
                    print("   " + line)
        if name in new and hidden(json.dumps(new[name], ensure_ascii=False)):
            print(f"WARNING  {name} contains hidden characters")
            count += name in old and old[name] == new[name]
    print(f"{count} differences")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
