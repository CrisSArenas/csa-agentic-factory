#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Check an address plan, and find free blocks. It only reads the file.

    python ip_plan.py plan.csv
    python ip_plan.py plan.csv --free 10.32.0.0/14 --size 20 --count 5

plan.csv has the columns: cidr,name,owner,parent
parent is empty, or the cidr of the block that this one lies in. A child inside its parent is no overlap.

Exit codes: 0 fine, 1 overlaps or wrong lines, 2 could not run.
"""
import argparse
import csv
import ipaddress
import sys

HOME = [ipaddress.ip_network(n) for n in ("192.168.0.0/24", "192.168.1.0/24", "192.168.178.0/24", "10.0.0.0/24")]
PRIVATE = [ipaddress.ip_network(n) for n in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "100.64.0.0/10", "fc00::/7")]
EXAMPLES = [ipaddress.ip_network(n) for n in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24", "2001:db8::/32")]


def read_plan(path):
    """Return (ranges, problems). Each range: {net, name, owner, parent}."""
    ranges, problems = [], []
    with open(path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or "cidr" not in [n.strip().lower() for n in reader.fieldnames]:
            raise ValueError("the first line must contain the column cidr")
        for number, raw in enumerate(reader, 2):
            row = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items() if not isinstance(v, list)}
            if not row.get("cidr"):
                continue
            try:
                net = ipaddress.ip_network(row["cidr"])
            except ValueError:
                try:
                    right = ipaddress.ip_network(row["cidr"], strict=False)
                    problems.append(f"WRONG    line {number}: {row['cidr']} does not begin at its border. Did you mean {right}?")
                except ValueError:
                    problems.append(f"WRONG    line {number}: {row['cidr']} is not a network")
                continue
            parent = None
            if row.get("parent"):
                try:
                    parent = ipaddress.ip_network(row["parent"])
                except ValueError:
                    problems.append(f"WRONG    line {number}: parent {row['parent']} is not a network")
            if parent and (parent.version != net.version or not net.subnet_of(parent)):
                problems.append(f"WRONG    line {number}: {net} does not lie in its parent {parent}")
            ranges.append({"net": net, "name": row.get("name") or "without a name", "owner": row.get("owner", ""), "parent": parent})
    return ranges, problems


def overlaps(ranges):
    """Pairs that overlap, unless one is the parent of the other (also over several levels)."""
    parents = {}
    for item in ranges:
        parents.setdefault(item["net"], set())
        if item["parent"]:
            parents[item["net"]].add(item["parent"])

    def is_above(high, low, seen=()):
        return any(p == high or (p not in seen and is_above(high, p, (*seen, p))) for p in parents.get(low, ()))

    found = []
    ordered = sorted(ranges, key=lambda r: (r["net"].version, int(r["net"].network_address), r["net"].prefixlen))
    for index, one in enumerate(ordered):
        for two in ordered[index + 1:]:
            if one["net"].version != two["net"].version or int(two["net"].network_address) > int(one["net"].broadcast_address):
                break
            if not is_above(one["net"], two["net"]) and not is_above(two["net"], one["net"]):
                found.append((one, two))
    return found


def warnings(ranges):
    out = []
    for item in ranges:
        net, label = item["net"], f"{item['net']} ({item['name']})"
        if any(net.version == h.version and net.overlaps(h) and net.prefixlen >= 16 for h in HOME) and net.prefixlen >= 20:
            out.append(f"HOME     {label} is common in homes. VPN users will have trouble")
        if any(net.version == e.version and net.overlaps(e) for e in EXAMPLES):
            out.append(f"EXAMPLE  {label} is only for documents")
        elif net.version == 4 and not any(p.version == 4 and net.subnet_of(p) for p in PRIVATE):
            out.append(f"PUBLIC   {label} is a public range. Does it belong to you?")
        if net.version == 6 and net.prefixlen > 64 and net.prefixlen not in (127, 128):
            out.append(f"IPV6     {label}: networks with devices need a /64")
    return out


def free_blocks(ranges, inside, size, count):
    """The first free blocks of this size in a larger block. Jumps over used parts."""
    if size < inside.prefixlen or size > inside.max_prefixlen:
        raise ValueError(f"size /{size} does not fit into {inside}")
    used = sorted((r["net"] for r in ranges if r["net"].version == inside.version and r["net"] != inside
                   and not inside.subnet_of(r["net"]) and r["net"].overlaps(inside)), key=lambda n: int(n.network_address))
    step, place, last, found = 1 << (inside.max_prefixlen - size), int(inside.network_address), int(inside.broadcast_address), []
    while place + step - 1 <= last and len(found) < count:
        block = ipaddress.ip_network((place, size))
        hit = next((u for u in used if u.overlaps(block)), None)
        if hit:
            after = int(hit.broadcast_address) + 1
            place = max(place + step, (after + step - 1) // step * step)
        else:
            found.append(block)
            place += step
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("plan")
    parser.add_argument("--free", metavar="CIDR", help="look for free blocks inside this one")
    parser.add_argument("--size", type=int, default=24, help="prefix length of the free blocks")
    parser.add_argument("--count", type=int, default=5)
    args = parser.parse_args()
    try:
        ranges, wrong = read_plan(args.plan)
        if not ranges and not wrong:
            raise ValueError("there are no ranges in this file")
        inside = ipaddress.ip_network(args.free) if args.free else None
        free = free_blocks(ranges, inside, args.size, args.count) if inside else []
    except (OSError, ValueError, UnicodeDecodeError) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    double, hints = overlaps(ranges), warnings(ranges)
    for line in wrong:
        print(line)
    for one, two in double:
        print(f"OVERLAP  {one['net']} ({one['name']}) and {two['net']} ({two['name']})")
    for line in hints:
        print(line)
    if inside:
        print(f"\nFree /{args.size} blocks in {inside}: " + (", ".join(map(str, free)) or "none"))
    print(f"{len(ranges)} ranges, {len(double)} overlaps, {len(hints)} warnings" + (f", {len(wrong)} wrong lines" if wrong else ""))
    return 1 if double or wrong else 0


if __name__ == "__main__":
    sys.exit(main())
