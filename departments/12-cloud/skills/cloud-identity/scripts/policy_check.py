#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Find dangerous lines in an AWS policy: rights, trust or resource policy. It reads files and changes nothing.

    python3 policy_check.py policy.json
    aws iam get-policy-version ... --query PolicyVersion.Document > policy.json

It knows common dangers by their names. It does not know your other policies, so "ok" is no proof.
Use it together with IAM Access Analyzer.

Exit codes: 0 nothing found, 1 something was found, 2 could not run.
"""
import argparse
import json
import sys
from fnmatch import fnmatchcase

STRONG = {
    "iam:createpolicyversion": "writes its own rights", "iam:setdefaultpolicyversion": "brings back older, wider rights",
    "iam:putrolepolicy": "writes its own rights", "iam:putuserpolicy": "writes its own rights", "iam:putgrouppolicy": "writes its own rights",
    "iam:attachrolepolicy": "gives itself any policy", "iam:attachuserpolicy": "gives itself any policy", "iam:attachgrouppolicy": "gives itself any policy",
    "iam:updateassumerolepolicy": "opens roles for itself", "iam:createaccesskey": "becomes another user", "iam:createloginprofile": "becomes another user",
    "iam:updateloginprofile": "becomes another user", "iam:addusertogroup": "joins a stronger group",
    "kms:putkeypolicy": "opens encrypted data", "s3:putbucketpolicy": "opens a bucket", "secretsmanager:getsecretvalue": "reads every secret",
}
STARTERS = {"lambda": "lambda:createfunction", "ec2": "ec2:runinstances", "ecs": "ecs:runtask", "glue": "glue:createjob", "cloudformation": "cloudformation:createstack",
            "sagemaker": "sagemaker:createnotebookinstance", "datapipeline": "datapipeline:createpipeline", "codebuild": "codebuild:createproject"}
SHARED_LOGINS = {"token.actions.githubusercontent.com": "GitHub", "gitlab.com": "GitLab", "app.terraform.io": "Terraform Cloud"}


def many(value):
    return value if isinstance(value, list) else [] if value is None else [value]


def allows(actions, wanted):
    return any(fnmatchcase(wanted, pattern.lower()) for pattern in actions)


def wide(resource):
    """True for everything, and for all roles, users, groups or policies of an account."""
    return resource == "*" or resource.startswith("arn:") and resource.split(":", 5)[-1] in ("*", "role/*", "user/*", "group/*", "policy/*", "secret:*", "key/*")


def principals(value):
    """Return every principal as text."""
    if isinstance(value, dict):
        return [str(inner) for group in value.values() for inner in many(group)]
    return [str(v) for v in many(value)]


def conditions(statement):
    """Return {key: [(operator, value)]} with small letters for the key."""
    out = {}
    for operator, pairs in (statement.get("Condition") or {}).items():
        for key, values in pairs.items():
            out.setdefault(key.lower(), []).extend((operator, str(v)) for v in many(values))
    return out


def check(policy):
    found, actions_everywhere, passes_any = [], [], None
    for number, statement in enumerate(many(policy.get("Statement")), 1):
        if statement.get("Effect") != "Allow":
            continue
        say = (lambda level, text, n=number: found.append((level, n, text)))
        actions, resources, limits = [str(a) for a in many(statement.get("Action"))], [str(r) for r in many(statement.get("Resource"))], conditions(statement)
        if "NotAction" in statement:
            say("HIGH", "NotAction allows everything that is not named, also services that do not exist yet")
        if "NotResource" in statement:
            say("HIGH", "NotResource allows everything that is not named")
        if "NotPrincipal" in statement:
            say("CRITICAL", "NotPrincipal with Allow lets in everybody who is not named")
        everywhere = "*" in resources
        if "*" in actions or "*:*" in actions:
            say("CRITICAL" if everywhere else "HIGH", "every action" + (" on every resource. This is an administrator" if everywhere else ""))
        elif everywhere:
            for action in actions:
                if action.endswith(":*"):
                    say("HIGH" if action.split(":")[0].lower() in {"s3", "iam", "lambda", "ec2", "kms", "secretsmanager", "sts", "organizations", "dynamodb", "rds", "ssm"} else "MEDIUM", f"{action} on every resource")
        if any(wide(r) for r in resources) and "*" not in actions:
            for name, why in STRONG.items():
                if allows(actions, name):
                    say("MEDIUM" if limits else "HIGH", f"{name}: {why}" + (". Limited only by the condition. Read it" if limits else ""))
        if allows(actions, "iam:passrole") and "*" not in actions and any(r == "*" or r.endswith(":role/*") for r in resources) and "iam:passedtoservice" not in limits:
            passes_any = number
        actions_everywhere += actions
        people = principals(statement.get("Principal"))
        if "*" in people:
            say("MEDIUM" if limits else "CRITICAL", "everybody in the world may use this" + (", limited only by the condition. Read it" if limits else ""))
        for host, name in SHARED_LOGINS.items():
            if any(p.endswith(f"oidc-provider/{host}") or p == host for p in people):
                subjects = [pair for key, pairs in limits.items() if key.startswith(host) and key.split(":")[-1] not in ("aud", "iss") for pair in pairs]
                if not subjects:
                    say("CRITICAL", f"every repository at {name} may take this role. The condition for sub is missing")
                elif any("Like" in operator and (value.startswith(("*", "repo:*")) or value.endswith("/*")) for operator, value in subjects):
                    say("HIGH", f"the condition for {name} is wide. Name the repository and the environment")
        if any(a.lower() in ("sts:assumerole", "sts:*") for a in actions) and any(p.startswith("arn:aws:iam::") and p.endswith(":root") or p.isdigit() for p in people) and "sts:externalid" not in limits:
            say("MEDIUM", "another account may take this role. If it belongs to a supplier, an ExternalId is missing")
    if passes_any:
        ways = [pattern for pattern in STARTERS.values() if allows(actions_everywhere, pattern)]
        text = "iam:PassRole on every role" + (f". Together with {', '.join(ways[:3])} this leads to any role" if ways else ". Name the roles")
        found.append(("CRITICAL" if ways else "HIGH", passes_any, text))
    order = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2}
    return sorted(found, key=lambda f: (order[f[0]], f[1]))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="+", metavar="FILE")
    args = parser.parse_args()
    bad = False
    for name in args.files:
        try:
            with open(name, encoding="utf-8-sig") as file:
                policy = json.load(file)
            policy = policy.get("PolicyVersion", policy).get("Document", policy) if isinstance(policy, dict) else None
            if not isinstance(policy, dict) or "Statement" not in policy:
                raise ValueError("this is not a policy. 'Statement' is missing")
            found = check(policy)
        except (OSError, ValueError, AttributeError) as error:
            print(f"Could not run: {name}: {error}", file=sys.stderr)
            return 2
        if len(args.files) > 1:
            print(f"{name}:")
        for level, number, text in found:
            print(f"{level:10}statement {number:<4}{text}")
        if not found:
            print("ok        no known danger. Your other policies were not read")
        bad = bad or bool(found)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
