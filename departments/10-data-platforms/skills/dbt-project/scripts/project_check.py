#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Look for risky dbt models in the files that dbt already wrote. It only reads.

    python project_check.py target/manifest.json
    python project_check.py target/manifest.json --run-results target/run_results.json

It opens no connection to the warehouse. Create the manifest with: dbt parse
Exit codes: 0 nothing found, 1 problems found, 2 could not run.
"""
import argparse
import json
import sys
from pathlib import Path

ORDER = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
KEY_TESTS = {"unique", "unique_combination_of_columns"}
BY_RANGE = {"insert_overwrite", "microbatch", "replace_where"}  # these replace a time range or partition, not rows by key


def check_models(manifest):
    """Return (level, model name, problem) for every model of the root project."""
    found = []
    project = manifest.get("metadata", {}).get("project_name")
    nodes = manifest.get("nodes", {})
    relations = {**nodes, **manifest.get("sources", {})}
    keyed = {n.get("attached_node") for n in nodes.values()
             if n.get("resource_type") == "test" and (n.get("test_metadata") or {}).get("name") in KEY_TESTS}
    for uid, node in sorted(nodes.items()):
        if node.get("resource_type") != "model" or (project and node.get("package_name") != project):
            continue
        config, name = node.get("config") or {}, node["name"]
        parents = (node.get("depends_on") or {}).get("nodes") or []
        sources = [p for p in parents if p.startswith("source.")]
        kind, strategy = config.get("materialized"), config.get("incremental_strategy")
        if kind == "incremental":
            if strategy == "append":
                found.append(("MEDIUM", name, "strategy append: a second run of the same input adds the rows again"))
            elif strategy not in BY_RANGE and not config.get("unique_key"):
                found.append(("HIGH", name, "incremental without unique_key: most adapters then only append"))
            if strategy == "microbatch":
                for parent in parents:
                    if not ((relations.get(parent) or {}).get("config") or {}).get("event_time"):
                        found.append(("MEDIUM", name, f"microbatch reads all of {parent.split('.', 2)[-1]} in every batch: "
                                                      "no event_time there. Fine only for a small table"))
                if config.get("full_refresh") is not False:
                    found.append(("LOW", name, "microbatch without full_refresh: false. One flag rebuilds all history"))
            if config.get("on_schema_change") in (None, "ignore"):
                found.append(("LOW", name, "on_schema_change is ignore: new columns will not appear in the table"))
        if kind not in ("ephemeral", None) and uid not in keyed:
            found.append(("MEDIUM", name, "no uniqueness test, so nobody proves what one row is"))
        if sources and len(parents) > len(sources):
            found.append(("MEDIUM", name, "reads raw sources and models together. Put a staging model in between"))
        if len(sources) > 1:
            found.append(("LOW", name, f"reads {len(sources)} raw sources. Staging should read one"))
        if not parents and node.get("language", "sql") == "sql" and " from " in " ".join((node.get("raw_code") or "").lower().split()):
            found.append(("MEDIUM", name, "has FROM but no ref() or source(). dbt cannot order it or move it to another schema"))
    return sorted(found, key=lambda f: (ORDER[f[0]], f[1]))


def slowest(results, top=10):
    """Return ([(seconds, share of all model time, id)], [(status, id)] that did not succeed)."""
    rows = results.get("results", [])
    models = [r for r in rows if r.get("unique_id", "").startswith(("model.", "snapshot."))]
    total = sum(r.get("execution_time") or 0 for r in models) or 1
    slow = sorted(((r.get("execution_time") or 0, r["unique_id"]) for r in models), reverse=True)[:top]
    bad = [(r.get("status"), r.get("unique_id")) for r in rows if r.get("status") not in ("success", "pass", "no-op")]
    return [(seconds, seconds / total, uid) for seconds, uid in slow], bad


def main(argv=None):
    parser = argparse.ArgumentParser(description="Look for risky dbt models. Reads files only.")
    parser.add_argument("manifest")
    parser.add_argument("--run-results")
    args = parser.parse_args(argv)
    try:
        manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
        results = json.loads(Path(args.run_results).read_text(encoding="utf-8")) if args.run_results else None
        if "nodes" not in manifest:
            raise ValueError("this is not a dbt manifest: it has no 'nodes'")
    except (OSError, ValueError) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    found = check_models(manifest)
    for level, name, problem in found:
        print(f"{level:<7} {name}: {problem}")
    if not found:
        print("Nothing found in the models. This does not prove that the numbers are right.")
    bad = []
    if results is not None:
        slow, bad = slowest(results)
        print("\nSlowest (share of all model time, added over all threads):")
        for seconds, share, uid in slow:
            print(f"  {seconds:>8.1f} s  {share:>4.0%}  {uid}")
        for status, uid in bad:
            print(f"  {status}: {uid}")
    return 1 if found or bad else 0


if __name__ == "__main__":
    sys.exit(main())
