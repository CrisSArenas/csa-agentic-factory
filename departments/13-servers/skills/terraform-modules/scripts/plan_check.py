#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Find the dangerous lines in a Terraform or OpenTofu plan. It reads one file and changes nothing.

    terraform plan -out=tf.plan
    terraform show -json tf.plan > plan.json
    python3 plan_check.py plan.json
    python3 plan_check.py plan.json --allow aws_db_instance.old

The JSON can contain secrets. Delete it afterwards. This script never prints values.
It knows common types by their names. It does not replace reading the plan.

Exit codes: 0 nothing dangerous, 1 something was found, 2 could not run.
"""
import argparse
import json
import re
import sys

DATA = re.compile(r"(^|_)(db|database|sql|postgresql|postgres|mysql|mssql|mariadb|mongo|mongodb|docdb|neptune|redshift|bigquery|dataset|filestore|firestore|memorydb|fsx|secret|rds|aurora|dynamodb|bigtable|spanner|cosmosdb|redis|elasticache|storage|bucket|s3_bucket|"
                  r"volume|ebs|efs|disk|filesystem|file_system|snapshot|backup|vault|kms|key|cluster|table|topic|queue|warehouse|opensearch|elasticsearch)(_|$)")
NOT_DATA = re.compile(r"(policy|firewall|_configuration$|parameter_group|subnet_group|option_group|iam|attachment|association|notification|binding|member|alarm|public_access_block|key_pair|route_table|versioning|firewall_rule|monitoring)")
RIGHTS = re.compile(r"(iam|role|policy|permission|access_control|binding|member)")
PROTECTION = ("deletion_protection", "enable_deletion_protection", "deletion_protection_enabled", "termination_protection", "purge_protection_enabled",
              "storage_encrypted", "encrypted", "encryption_at_rest_enabled", "block_public_acls", "block_public_policy", "ignore_public_acls", "restrict_public_buckets")
OPENING = ("publicly_accessible", "public_network_access_enabled", "allow_blob_public_access", "allow_nested_items_to_be_public", "skip_final_snapshot", "force_destroy")
WORLD = {"0.0.0.0/0", "::/0"}


def holds_data(kind):
    return bool(DATA.search(kind)) and not NOT_DATA.search(kind)


def words(value):
    """Yield every text inside nested lists and dictionaries."""
    if isinstance(value, dict):
        for inner in value.values():
            yield from words(inner)
    elif isinstance(value, list):
        for inner in value:
            yield from words(inner)
    elif isinstance(value, str):
        yield value


def open_to_world(kind, value):
    """Return True if something may ENTER from everywhere. Outgoing rules do not count."""
    if not isinstance(value, dict):
        return False
    if value.get("type") == "egress" or value.get("direction") in ("EGRESS", "Outbound", "egress") or "egress_rule" in kind or value.get("egress") is True:
        return False
    return any(w in WORLD for key, inner in value.items() if key != "egress" for w in words(inner)) and re.search(r"security_group|firewall|nacl|acl|network_security", kind) is not None


def check(plan, allowed=()):
    """Return (findings, numbers). A finding is (level, address, text)."""
    found, numbers = [], {"add": 0, "change": 0, "replace": 0, "destroy": 0}
    for item in plan.get("resource_changes", []):
        change = item.get("change") or {}
        actions, kind, address = change.get("actions") or [], item.get("type", ""), item.get("address", "?")
        before, after = change.get("before"), change.get("after")
        if item.get("mode") == "data" or actions in (["no-op"], ["read"], []):
            continue
        say = (lambda level, text: found.append(("ok" if address in allowed else level, address, text + (" (allowed by you)" if address in allowed else ""))))
        if "delete" in actions:
            new = "create" in actions
            numbers["replace" if new else "destroy"] += 1
            reason = ", ".join(sorted({str(p[0]) for p in change.get("replace_paths") or [] if p}))
            text = ("will be replaced" + (f" because of: {reason}" if reason else "")) if new else "will be destroyed"
            if holds_data(kind):
                say("CRITICAL", text + ". It holds data")
            else:
                say("MEDIUM", text)
            if not new:
                continue
        elif "create" in actions:
            numbers["add"] += 1
        elif "update" in actions:
            numbers["change"] += 1
        before, after = before if isinstance(before, dict) else {}, after if isinstance(after, dict) else {}
        for name in PROTECTION:
            if before.get(name) is True and after.get(name) is False:
                say("HIGH", f"{name} is switched off")
        for name in OPENING:
            if after.get(name) is True and before.get(name) is not True:
                say("HIGH", f"{name} is switched on")
        if open_to_world(kind, after) and not open_to_world(kind, before):
            say("HIGH", "the whole internet may enter")
        if RIGHTS.search(kind) and "delete" not in actions:
            text = " ".join(words(after))
            wide = re.search(r'"Action"\s*:\s*\[?\s*"\*"|AdministratorAccess|roles/owner|roles/editor|cluster-admin|allUsers|allAuthenticatedUsers', text)
            old = re.search(r'"Action"\s*:\s*\[?\s*"\*"|AdministratorAccess|roles/owner|roles/editor|cluster-admin|allUsers|allAuthenticatedUsers', " ".join(words(before)))
            if wide and not old:
                say("HIGH", "gives very wide rights, or opens something for everybody")
    drift = [d for d in plan.get("resource_drift", []) if (d.get("change") or {}).get("actions") not in (["no-op"], None)]
    for item in drift:
        found.append(("MEDIUM", item.get("address", "?"), "was changed outside of the code (drift)"))
    return found, numbers


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("plan", help="output of: terraform show -json tf.plan")
    parser.add_argument("--allow", action="append", default=[], metavar="ADDRESS", help="this deletion or change is wanted")
    args = parser.parse_args()
    try:
        with open(args.plan, encoding="utf-8-sig") as file:
            plan = json.load(file)
        if not isinstance(plan, dict) or "format_version" not in plan or "planned_values" not in plan and "resource_changes" not in plan:
            raise ValueError("this is not the JSON of a plan")
        found, numbers = check(plan, args.allow)
    except (OSError, ValueError) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    order = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "ok": 3}
    for level, address, text in sorted(found, key=lambda f: order[f[0]]):
        print(f"{level:10}{address:42} {text}")
    print("ok        " + ", ".join(f"{n} to {name}" for name, n in numbers.items()))
    return 1 if any(f[0] != "ok" for f in found) else 0


if __name__ == "__main__":
    sys.exit(main())
