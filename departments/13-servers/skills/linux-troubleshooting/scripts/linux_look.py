#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""First look at a Linux machine: what is short? It only reads /proc and the disks.

    python3 linux_look.py
    python3 linux_look.py --json

No root needed. It never prints command lines or environment variables, because they can contain secrets.
The limits (90% disk, 10% available memory, 20% pressure) are rules of thumb.

Exit codes: 0 nothing is short, 1 something is short, 2 could not run (not Linux), 3 some values could not be read.
"""
import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path

ORDER = {"HIGH": 0, "MEDIUM": 1, "ok": 2, "unknown": 3}
REAL = {"ext2", "ext3", "ext4", "xfs", "btrfs", "zfs", "f2fs", "jfs", "nfs", "nfs4", "cifs", "ceph", "fuse.glusterfs", "vfat"}


def read(root, name):
    try:
        return (Path(root) / name).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def pressure(text):
    """Return {'some': avg60, 'full': avg60} from a file in /proc/pressure."""
    values = {}
    for line in (text or "").splitlines():
        kind, *parts = line.split()
        values[kind] = float(dict(p.split("=", 1) for p in parts if "=" in p).get("avg60", 0))
    return values


def look_pressure(root):
    out = []
    for name, label in (("cpu", "processor"), ("memory", "memory wait"), ("io", "disk wait")):
        text = read(root, f"proc/pressure/{name}")
        if text is None:
            out.append(("unknown", label, "the kernel does not offer pressure values. Use vmstat 1"))
            continue
        value = pressure(text)
        some, full = value.get("some", 0.0), value.get("full", 0.0)
        worst = full if name == "memory" else some
        level = "HIGH" if worst >= (10 if name == "memory" else 40) else "MEDIUM" if some >= 20 else "ok"
        out.append((level, label, f"in the last minute, work had to wait {some:.0f}% of the time" + (f", all of it {full:.0f}%" if full >= 1 and name != "cpu" else "")))
    return out


def look_memory(root):
    text = read(root, "proc/meminfo")
    if not text:
        return [("unknown", "memory", "cannot read /proc/meminfo")]
    values = {line.split(":")[0]: int(line.split()[1]) for line in text.splitlines() if ":" in line and len(line.split()) > 1}
    total, free = values.get("MemTotal", 0), values.get("MemAvailable", values.get("MemFree", 0))
    share = 100 * free / total if total else 0
    swap = values.get("SwapTotal", 0) - values.get("SwapFree", 0)
    note = f"{share:.0f}% available ({free / 1048576:.1f} of {total / 1048576:.1f} GB)" + (f", {swap / 1048576:.1f} GB in swap" if swap > 51200 else "")
    return [("HIGH" if share < 5 else "MEDIUM" if share < 10 else "ok", "memory", note)]


def look_disks(root, stat=os.statvfs if hasattr(os, "statvfs") else None):
    out, seen = [], set()
    for line in (read(root, "proc/mounts") or "").splitlines():
        parts = line.split()
        if len(parts) < 4 or parts[2] not in REAL or parts[0] in seen:
            continue
        seen.add(parts[0])
        place = parts[1].replace("\\040", " ")
        if parts[2] in ("nfs", "nfs4", "cifs", "ceph"):
            out.append(("unknown", f"disk {place}", "network storage. Not asked, because a dead server would stop this script. Try: timeout 5 df -h"))
            continue
        try:
            s = stat(place)
        except OSError:
            out.append(("unknown", f"disk {place}", "cannot be read"))
            continue
        if not s.f_blocks:
            continue
        used = 100 * (1 - s.f_bavail / max(s.f_blocks - s.f_bfree + s.f_bavail, 1))
        level = "HIGH" if used >= 97 else "MEDIUM" if used >= 90 else "ok"
        out.append((level, f"disk {place}", f"{used:.0f}% full, {s.f_bavail * s.f_frsize / 1e9:.1f} GB free"))
        if s.f_files and 100 * (1 - s.f_favail / s.f_files) >= 90:
            out.append(("HIGH", f"disk {place}", f"{100 * (1 - s.f_favail / s.f_files):.0f}% of the possible files exist (inodes). Space is not the problem"))
        if "ro" in parts[3].split(",") and place not in ("/boot", "/usr"):
            out.append(("MEDIUM", f"disk {place}", "is mounted read-only. On purpose, or after an error? See dmesg"))
    return out


def look_processes(root):
    """Count the states, and name the programs that hang or are dead."""
    hanging, dead, total = Counter(), Counter(), 0
    for folder in (Path(root) / "proc").glob("[0-9]*"):
        text = read(root, folder.relative_to(root) / "stat")
        if not text or ")" not in text:
            continue
        total += 1
        name, rest = text[text.index("(") + 1:text.rindex(")")], text[text.rindex(")") + 1:].split()
        if rest and rest[0] == "D":
            hanging[name] += 1
        elif rest and rest[0] == "Z":
            dead[name] += 1
    out = []
    if hanging:
        number = sum(hanging.values())
        out.append(("HIGH" if number >= 5 else "MEDIUM", "processes", f"{number} hang in the kernel (state D), mostly disk or network storage: {', '.join(n for n, _ in hanging.most_common(3))}"))
    if sum(dead.values()) >= 20:
        out.append(("MEDIUM", "processes", f"{sum(dead.values())} are dead and not collected (state Z): {', '.join(n for n, _ in dead.most_common(3))}"))
    return out or [("ok", "processes", f"{total}, none hangs")]


def look_load(root):
    load, cores = (read(root, "proc/loadavg") or "").split(), (read(root, "proc/cpuinfo") or "").count("processor\t:")
    if len(load) < 3:
        return [("unknown", "load", "cannot be read")]
    trend = "rising" if float(load[0]) > 1.3 * float(load[2]) else "falling" if float(load[0]) < 0.7 * float(load[2]) else "steady"
    return [("ok", "load", f"{load[0]} on {cores or '?'} cores, {trend}. Alone it proves nothing")]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--root", default="/", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if not (Path(args.root) / "proc" / "meminfo").exists():
        print("Could not run: this is not a Linux system, or /proc is missing", file=sys.stderr)
        return 2
    found = look_pressure(args.root) + look_memory(args.root) + look_disks(args.root) + look_processes(args.root) + look_load(args.root)
    found.sort(key=lambda f: ORDER[f[0]])
    if args.json:
        print(json.dumps([dict(zip(("level", "what", "value"), f)) for f in found], indent=2))
    else:
        for level, what, value in found:
            print(f"{level:8}{what:22}{value}")
    levels = {f[0] for f in found}
    return 1 if levels & {"HIGH", "MEDIUM"} else 3 if "unknown" in levels else 0


if __name__ == "__main__":
    sys.exit(main())
