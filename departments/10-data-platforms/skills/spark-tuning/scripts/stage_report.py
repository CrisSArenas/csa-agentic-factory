#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Show where a Spark application spent its time, from its event log. It only reads.

    python stage_report.py events_1_app-2026            (one file)
    python stage_report.py eventlog_v2_app-2026/        (a folder of rolled files)
    python stage_report.py log.json --top 5

Compressed logs must be unpacked first, for example with: zstd -d FILE
Exit codes: 0 nothing found, 1 problems found, 2 could not run, 3 some lines could not be read.
It prints stage names and numbers. It does not print data, settings or SQL text.
"""
import argparse
import json
import sys
from pathlib import Path
from statistics import median

MB = 1024 * 1024
SKEW_FACTOR, SKEW_BYTES = 5, 256 * MB  # the defaults of Spark's own skew rule for joins


def read_events(files):
    """Return (stages, number of unreadable lines). Keeps only what the report needs."""
    stages, broken = {}, 0
    for path in files:
        with open(path, encoding="utf-8") as lines:
            for line in lines:
                try:
                    event = json.loads(line)
                except ValueError:
                    broken += bool(line.strip())
                    continue
                if not isinstance(event, dict):
                    broken += 1
                elif event.get("Event") == "SparkListenerStageCompleted":
                    info = event["Stage Info"]
                    stages.setdefault(info["Stage ID"], {"tasks": [], "failed": 0})["name"] = info.get("Stage Name", "")
                elif event.get("Event") == "SparkListenerTaskEnd":
                    add_task(stages.setdefault(event["Stage ID"], {"tasks": [], "failed": 0}), event)
    return stages, broken


def add_task(stage, event):
    info, metrics = event["Task Info"], event.get("Task Metrics") or {}
    if info.get("Killed"):
        return  # usually the slower copy of a speculative task
    if info.get("Failed") or not metrics:
        stage["failed"] += 1
        return
    shuffle = metrics.get("Shuffle Read Metrics") or {}
    stage["tasks"].append({
        "ms": info["Finish Time"] - info["Launch Time"],
        "run": metrics.get("Executor Run Time", 0), "gc": metrics.get("JVM GC Time", 0),
        "spill": metrics.get("Disk Bytes Spilled", 0),
        "bytes": (metrics.get("Input Metrics") or {}).get("Bytes Read", 0)
        + shuffle.get("Remote Bytes Read", 0) + shuffle.get("Local Bytes Read", 0)})


def judge(stage):
    """Return the numbers of one stage and a list of findings."""
    tasks = stage["tasks"]
    times, sizes = [t["ms"] for t in tasks] or [0], [t["bytes"] for t in tasks] or [0]
    run = sum(t["run"] for t in tasks)
    row = {"name": stage.get("name", "")[:60], "tasks": len(tasks), "total_s": sum(times) / 1000,
           "mid_s": median(times) / 1000, "max_s": max(times) / 1000, "mid_mb": median(sizes) / MB, "max_mb": max(sizes) / MB,
           "spill_gb": sum(t["spill"] for t in tasks) / MB / 1024, "gc": sum(t["gc"] for t in tasks) / run if run else 0}
    found = []
    if max(sizes) > SKEW_BYTES and max(sizes) > SKEW_FACTOR * median(sizes):
        found.append("SKEW: one task reads far more than the middle one. Look for one key or null with most of the rows")
    elif len(tasks) > 1 and max(times) > 30000 and max(times) > SKEW_FACTOR * median(times):
        found.append("SLOW TASK, but not more data: a bad node, a slow file, or a few expensive rows")
    if row["spill_gb"] > 1:
        found.append(f"SPILL: {row['spill_gb']:.1f} GB to disk. Partitions are too large for the memory of a task")
    if row["gc"] > 0.1:
        found.append(f"MEMORY: {row['gc']:.0%} of the run time is garbage collection")
    if len(tasks) >= 1000 and median(times) < 200:
        found.append("TINY TASKS: many tasks under 0.2 s. Too many files or partitions")
    if stage["failed"]:
        found.append(f"FAILED TASKS: {stage['failed']}. Read the error of the first one")
    return row, found


def log_files(path):
    path = Path(path)
    if path.is_dir():
        # events_1_app, events_2_app, ... sorted by their number
        return sorted((p for p in path.iterdir() if p.name.startswith("events_")), key=lambda p: int(p.name.split("_")[1]))
    return [path]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Where did a Spark application spend its time? Reads files only.")
    parser.add_argument("log")
    parser.add_argument("--top", type=int, default=10, help="number of stages to show")
    args = parser.parse_args(argv)
    try:
        stages, broken = read_events(log_files(args.log))
    except UnicodeDecodeError:
        print("Could not run: the log is compressed. Unpack it first, for example: zstd -d FILE", file=sys.stderr)
        return 2
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Could not run: {type(error).__name__}: {error}", file=sys.stderr)
        return 2
    if not stages:
        print("Could not run: no finished tasks in this file. Is it a Spark event log?", file=sys.stderr)
        return 2
    rows = sorted(((uid, *judge(stage)) for uid, stage in stages.items()), key=lambda r: -r[1]["total_s"])
    total = sum(row["total_s"] for _, row, _ in rows) or 1
    print("stage  share  tasks   middle     max    middle      max   name")
    for uid, row, found in rows[:args.top]:
        print(f"{uid:>5}  {row['total_s'] / total:>4.0%}  {row['tasks']:>5}  {row['mid_s']:>6.1f}s {row['max_s']:>6.1f}s "
              f"{row['mid_mb']:>6.0f}MB {row['max_mb']:>6.0f}MB   {row['name']}")
        for text in found:
            print(f"       {text}")
    print("\nShare = part of all task time. It is not the same as waiting time: one slow task alone holds up a whole stage.")
    if broken:
        print(f"{broken} lines could not be read, so the numbers may be incomplete.")
        return 3
    return 1 if any(found for _, _, found in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
