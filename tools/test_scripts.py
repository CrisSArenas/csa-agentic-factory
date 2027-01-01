#!/usr/bin/env python3
"""Run the tests of all scripts in the departments, side by side.

Part of CSA Agentic Factory by Cristian Arenas. Copyright 2026. Apache-2.0.
https://github.com/CrisSArenas/csa-agentic-factory

    python tools/test_scripts.py

Exit code 0: all passed. 1: at least one failed or none was found.
"""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(test):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
    try:
        done = subprocess.run([sys.executable, test.name], cwd=test.parent, env=env, timeout=120,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    except subprocess.TimeoutExpired:
        return test, False, "took longer than 120 seconds"
    text = done.stdout.decode("utf-8", "replace")
    # A file that runs no tests must not count as passed
    return test, done.returncode == 0 and "Ran 0 tests" not in text and "Ran " in text, text


def main():
    tests = sorted((ROOT / "departments").glob("*/skills/*/scripts/test_*.py"))
    with ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        results = list(pool.map(run, tests))
    failed = 0
    for test, good, text in results:
        if not good:
            failed += 1
            print(f"FAILED  {test.relative_to(ROOT).as_posix()}\n{text}")
    print(f"{len(tests)} test files, {failed} failed")
    return 1 if failed or not tests else 0


if __name__ == "__main__":
    sys.exit(main())
