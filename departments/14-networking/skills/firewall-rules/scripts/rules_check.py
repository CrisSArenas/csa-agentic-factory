#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Read exported firewall rules, and find the dangerous and the useless ones. It only reads the file.

    python rules_check.py rules.csv

Columns, in the order in which the firewall checks the rules (first fit wins):
    id,action,src,dst,service,hits,owner,comment
src and dst: any, an address or a network. Several with a space or ;
service: any, tcp/443, udp/53, tcp/8000-8100. Several with a space or ;
hits, owner and comment may be empty. Names that are not addresses are compared as text.

Exit codes: 0 nothing found, 1 findings, 2 could not run, 3 nothing found, but some parts were not understood.
"""
import argparse
import csv
import ipaddress
import re
import sys

ADMIN = {22: "SSH", 23: "Telnet", 135: "Windows RPC", 445: "file sharing", 1433: "SQL Server", 1521: "Oracle", 3306: "MySQL",
         3389: "remote desktop", 5432: "PostgreSQL", 5900: "VNC", 5985: "WinRM", 6379: "Redis", 9200: "Elasticsearch", 27017: "MongoDB"}
ANY = {"any", "*", "all", "0.0.0.0/0", "::/0", ""}
ORDER = ("OPEN ADMIN", "ANY TO ANY", "WIDE", "NEVER REACHED", "DOUBLE", "NO HITS", "NO OWNER")


def split(text):
    return [part for part in re.split(r"[;\s]+", (text or "").strip().lower()) if part] or ["any"]


def read_place(text, unknown):
    """Return a list of networks, names, or [None] for everything."""
    places = []
    for part in split(text):
        if part in ANY:
            return [None]
        try:
            places.append(ipaddress.ip_network(part, strict=False))
        except ValueError:
            places.append(part)
            unknown.add(part)
    return places


def read_service(text, unknown):
    """Return a list of (protocol, first, last), or [None] for everything."""
    services = []
    for part in split(text):
        if part in ANY:
            return [None]
        match = re.fullmatch(r"(tcp|udp|sctp)(?:/(\d+)(?:-(\d+))?)?", part)
        if match:
            first = int(match.group(2) or 0)
            services.append((match.group(1), first, int(match.group(3) or match.group(2) or 65535)))
        else:
            services.append((part, 0, 65535))
            if part not in ("icmp", "icmpv6", "esp", "gre", "ah"):
                unknown.add(part)
    return services


def read_rules(path):
    unknown, rules = set(), []
    with open(path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        names = {n.strip().lower() for n in reader.fieldnames or []}
        missing = {"id", "action", "src", "dst", "service"} - names
        if missing:
            raise ValueError(f"these columns are missing: {', '.join(sorted(missing))}")
        for raw in reader:
            row = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items() if not isinstance(v, list)}
            if not row.get("id"):
                continue
            hits = row.get("hits", "").replace(",", "")
            rules.append({"id": row["id"], "allow": row["action"].lower() in ("allow", "accept", "permit", "pass"),
                          "src": read_place(row["src"], unknown), "dst": read_place(row["dst"], unknown),
                          "service": read_service(row["service"], unknown), "hits": int(hits) if hits.isdigit() else None,
                          "owner": row.get("owner", ""), "has_owner": "owner" in names})
    return rules, unknown


def place_covers(big, small):
    if None in big:
        return True
    if None in small:
        return False

    def inside(one):
        return any(one == b or (not isinstance(one, str) and not isinstance(b, str) and one.version == b.version and one.subnet_of(b)) for b in big)

    return all(inside(one) for one in small)


def service_covers(big, small):
    if None in big:
        return True
    if None in small:
        return False
    return all(any(b[0] == s[0] and b[1] <= s[1] and s[2] <= b[2] for b in big) for s in small)


def covers(one, two):
    return place_covers(one["src"], two["src"]) and place_covers(one["dst"], two["dst"]) and service_covers(one["service"], two["service"])


def from_internet(places):
    """Everything, or a very large public range."""
    return None in places or any(not isinstance(p, str) and p.prefixlen <= (8 if p.version == 4 else 16) and not p.is_private for p in places)


def check(rules):
    """Return a list of (kind, rule id, text)."""
    found = []
    for index, rule in enumerate(rules):
        earlier = next((r for r in rules[:index] if covers(r, rule)), None)
        if earlier:
            same = covers(rule, earlier)
            kind = "DOUBLE" if same and earlier["allow"] == rule["allow"] else "NEVER REACHED"
            other = "" if earlier["allow"] == rule["allow"] else ", which does the opposite"
            found.append((kind, rule["id"], f"rule {earlier['id']} comes first and covers it{other}"))
        if rule["allow"]:
            open_src, open_dst, open_service = None in rule["src"], None in rule["dst"], None in rule["service"]
            if open_src and open_dst:
                found.append(("ANY TO ANY", rule["id"], "allows every source and every target" + (", for every service" if open_service else "")))
            elif from_internet(rule["src"]):
                names = sorted({name for port, name in ADMIN.items() if service_covers(rule["service"], [("tcp", port, port)])})
                if names:
                    found.append(("OPEN ADMIN", rule["id"], "from everywhere: " + (", ".join(names) if len(names) < 5 else f"{len(names)} kinds of administration and databases")))
            elif open_service and (open_dst or any(not isinstance(p, str) and p and p.num_addresses > 256 for p in rule["dst"])):
                found.append(("WIDE", rule["id"], "every service to a large target"))
        if rule["hits"] == 0 and not earlier:
            found.append(("NO HITS", rule["id"], "since the counters started. Is it only for an emergency or the end of the year?"))
        if rule["has_owner"] and not rule["owner"]:
            found.append(("NO OWNER", rule["id"], "nobody can say why it is there"))
    return sorted(found, key=lambda f: ORDER.index(f[0]))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("rules")
    args = parser.parse_args()
    try:
        rules, unknown = read_rules(args.rules)
        if not rules:
            raise ValueError("there are no rules in this file")
    except (OSError, ValueError, UnicodeDecodeError) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    found = check(rules)
    for kind, number, text in found:
        print(f"{kind:14} rule {number}: {text}")
    last = rules[-1]
    if last["allow"] or not (None in last["src"] and None in last["dst"] and None in last["service"]):
        print("NOTE           the last rule does not deny everything. Is this done by the firewall itself, and is it in the log?")
    if unknown:
        print(f"NOT UNDERSTOOD {', '.join(sorted(unknown)[:10])}: compared only as text. Replace names with addresses for a complete check")
    counts = ", ".join(f"{sum(f[0] == k for f in found)} {k.lower()}" for k in ORDER if any(f[0] == k for f in found))
    print(f"\n{len(rules)} rules. {counts or 'Nothing found'}")
    return 1 if found else 3 if unknown else 0


if __name__ == "__main__":
    sys.exit(main())
