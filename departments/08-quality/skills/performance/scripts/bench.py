#!/usr/bin/env python3
# CSA Agentic Factory by Cristian Arenas. Copyright 2026. Apache-2.0.
"""Time one or two commands several times and compare the middle values.

    python bench.py --runs 10 -- python job.py
    python bench.py --runs 10 --before "python old.py" --after "python new.py"

The commands are started on this computer. Only use commands you trust.
Exit codes: 0 measured, 2 could not run.
"""
import argparse
import os
import shlex
import statistics
import subprocess
import sys
import time


def measure(command, runs, warmup=1, clock=time.perf_counter, run=subprocess.run):
    """Return the time of each run in seconds. Warm-up runs are not counted."""
    times = []
    for number in range(warmup + runs):
        start = clock()
        done = run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        took = clock() - start
        if done.returncode != 0:
            raise RuntimeError(f"command failed with exit code {done.returncode}")
        if number >= warmup:
            times.append(took)
    return times


def words(command):
    """Windows reads the line itself. Cutting it here would eat the \\ of its paths."""
    return command if os.name == "nt" else shlex.split(command)


def summary(times):
    """Middle value, smallest and largest."""
    return {"median": statistics.median(times), "min": min(times), "max": max(times)}


def compare(before, after):
    """Say if the difference is larger than the noise of the measurement."""
    old, new = summary(before), summary(after)
    change = (new["median"] - old["median"]) / old["median"] * 100
    if new["max"] < old["min"]:
        verdict = "faster"
    elif new["min"] > old["max"]:
        verdict = "slower"
    else:
        verdict = "not clear, the ranges overlap"
    return change, verdict


def show(name, times):
    s = summary(times)
    print(f"{name:7} middle {s['median']:.3f} s   from {s['min']:.3f} to {s['max']:.3f} s   {len(times)} runs")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Time commands and compare them.")
    parser.add_argument("--runs", type=int, default=10)
    parser.add_argument("--before")
    parser.add_argument("--after")
    parser.add_argument("command", nargs="*")
    args = parser.parse_args(argv)
    if args.runs < 3:
        parser.error("use at least 3 runs")
    if bool(args.before) != bool(args.after):
        parser.error("--before and --after belong together")
    try:
        if args.before:
            old, new = words(args.before), words(args.after)
            before, after = [], []
            for number in range(args.runs):  # by turns, so that a busy minute hits both
                before += measure(old, 1, warmup=number == 0)
                after += measure(new, 1, warmup=number == 0)
            show("before", before)
            show("after", after)
            change, verdict = compare(before, after)
            print(f"change  {change:+.1f} %   {verdict}")
        elif args.command:
            show("time", measure(args.command, args.runs))
        else:
            parser.error("give a command, or --before and --after")
    except (OSError, RuntimeError) as error:
        print(f"ERROR   {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
