#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Find habits in Airflow Dag files that slow down parsing or break a second run. It only reads.

    python dag_lint.py dags/
    python dag_lint.py dags/orders.py

It reads the text of the files and never imports or runs them, so Airflow is not needed.
It sees what is written in the file, not what a factory function builds at run time.
For names that changed between major versions, use: ruff check dags/ --select AIR3
Exit codes: 0 nothing found, 1 problems found, 2 could not run, 3 some files could not be read.
"""
import argparse
import ast
import sys
from pathlib import Path

ORDER = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
CLOCK = {"datetime.now", "datetime.utcnow", "datetime.today", "date.today", "pendulum.now", "pendulum.today",
         "datetime.datetime.now", "datetime.datetime.utcnow", "datetime.datetime.today", "datetime.date.today"}
LOOKUP = {"Variable.get", "Connection.get", "BaseHook.get_connection"}
NETWORK = {"requests", "httpx", "boto3", "urllib", "psycopg2", "sqlalchemy"}
HEAVY = {"pandas", "numpy", "torch", "tensorflow", "sklearn", "pyspark", "polars"}


def dotted(node):
    """a.b.c as text, or an empty string."""
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    return ".".join([node.id, *reversed(parts)]) if isinstance(node, ast.Name) else ""


def is_dag(node):
    return isinstance(node, ast.Call) and dotted(node.func).split(".")[-1] in ("DAG", "dag")


def is_dag_function(node):
    return any(dotted(d.func if isinstance(d, ast.Call) else d).split(".")[-1] == "dag" for d in node.decorator_list)


def parsed_code(tree):
    """All nodes that run each time the file is parsed. Bodies of task functions do not run then."""
    todo = list(tree.body)
    while todo:
        node = todo.pop()
        yield node
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            defaults = node.args.defaults + [d for d in node.args.kw_defaults if d]
            todo += node.decorator_list + defaults + (node.body if is_dag_function(node) else [])
        elif isinstance(node, ast.Lambda):
            continue
        else:
            todo += ast.iter_child_nodes(node)


def lint(text):
    """Return (level, line, problem) for the text of one file."""
    tree = ast.parse(text)
    found = set()
    top = list(parsed_code(tree))
    inside = {id(n) for n in top}
    for node in top:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            for name in names:
                if name.split(".")[0] in HEAVY:
                    found.add(("LOW", node.lineno, f"imports {name} at the top. It loads at every parse. Import it in the task"))
        if not isinstance(node, ast.Call):
            continue
        name = dotted(node.func)
        if name in LOOKUP:
            found.add(("HIGH", node.lineno, f"{name}() runs at every parse. Use a template or call it in the task"))
        elif name.split(".")[0] in NETWORK and "." in name:
            found.add(("HIGH", node.lineno, f"{name}() runs at every parse. Move it into a task"))
        elif name in CLOCK:
            found.add(("HIGH", node.lineno, f"{name}() at parse time changes the Dag at every parse"))
        words = {k.arg: k.value for k in node.keywords}
        if name.split(".")[-1].endswith("Sensor") and "mode" not in words and "deferrable" not in words:
            found.add(("MEDIUM", node.lineno, f"{name} holds a worker slot while it waits. Set deferrable=True or mode='reschedule'"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and id(node) not in inside and dotted(node.func) in CLOCK:
            found.add(("MEDIUM", node.lineno, f"{dotted(node.func)}() in a function: a retry tomorrow reads other data. Use the date of the run"))
    for node in (n for n in top if is_dag(n)):
        words = {k.arg for k in node.keywords}
        if None in words:
            continue  # **settings: the values are not visible here
        if "schedule" not in words:
            found.add(("LOW", node.lineno, "the Dag has no schedule. Write schedule=None if it is started by hand"))
        if "retries" not in text:
            found.add(("MEDIUM", node.lineno, "no retries in this file. The default is 0, unless the owner changed it"))
    return sorted(found, key=lambda f: (ORDER[f[0]], f[1], f[2]))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Find risky habits in Airflow Dag files. Reads files only.")
    parser.add_argument("path")
    root = Path(parser.parse_args(argv).path)
    files = [root] if root.is_file() else sorted(root.rglob("*.py"))
    if not files:
        print(f"Could not run: no Python files in {root}", file=sys.stderr)
        return 2
    count = unread = 0
    for path in files:
        try:
            found = lint(path.read_text(encoding="utf-8"))
        except (OSError, ValueError, SyntaxError) as error:
            unread += 1
            print(f"NOT READ {path}: {error}")
            continue
        count += len(found)
        for level, line, problem in found:
            print(f"{level:<7} {path}:{line}: {problem}")
    print(f"{len(files) - unread} of {len(files)} files read, {count} problems")
    return 3 if unread else 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
