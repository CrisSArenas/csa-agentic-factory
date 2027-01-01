#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""First look at a Kubernetes namespace. It only reads.

    python triage.py -n shop
    python triage.py -n shop --context prod-eu
    python triage.py --from-dir saved/      (pods.json, events.json, services.json, ...)

Exit codes: 0 nothing found, 1 problems found, 2 could not run, 3 some parts could not be read.
It never prints environment variables, secrets or log lines.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

KINDS = ("pods", "events", "services", "endpointslices", "deployments", "persistentvolumeclaims", "nodes")
ORDER = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
EXIT_CODES = {
    0: "it ended normally. A program that ends belongs in a Job",
    1: "the program stopped with an error",
    2: "the program stopped with an error",
    126: "the command cannot be run",
    127: "the command was not found",
    137: "killed from outside",
    139: "crash in memory access",
    143: "asked to stop",
}


def read_cluster(kind, namespace, context):
    """Return (items, error). Uses only `kubectl get`."""
    command = ["kubectl", "get", kind, "-o", "json", "--request-timeout=20s"]
    if context:
        command += ["--context", context]
    if kind != "nodes":
        command += ["-n", namespace]
    try:
        done = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=40)
    except FileNotFoundError:
        return None, "kubectl is not installed"
    except subprocess.TimeoutExpired:
        return None, "no answer from the cluster after 40 seconds"
    if done.returncode:
        return None, (done.stderr.strip().splitlines() or ["unknown error"])[-1][:200]
    return json.loads(done.stdout).get("items", []), None


def read_folder(kind, folder):
    path = Path(folder) / f"{kind}.json"
    if not path.exists():
        return None, f"{path.name} is not in the folder"
    try:
        return json.loads(path.read_text(encoding="utf-8")).get("items", []), None
    except ValueError as error:
        return None, f"{path.name} is not valid JSON: {error}"


def name_of(item):
    return item.get("metadata", {}).get("name", "?")


def check_pod(pod, ns):
    """Return a list of (level, object, problem, next command)."""
    found, name = [], name_of(pod)
    status, spec = pod.get("status", {}), pod.get("spec", {})
    describe = f"kubectl describe pod {name} -n {ns}"
    phase = status.get("phase")
    if status.get("reason") == "Evicted":
        return [("MEDIUM", f"pod/{name}", f"evicted: {status.get('message', '')[:140]}", describe)]
    if phase == "Succeeded":
        return []
    for condition in status.get("conditions", []):
        if condition.get("type") == "PodScheduled" and condition.get("status") == "False":
            found.append(("HIGH", f"pod/{name}", f"has no node: {condition.get('message', condition.get('reason', ''))[:200]}", describe))
    containers = [(c, "init container") for c in status.get("initContainerStatuses", [])]
    containers += [(c, "container") for c in status.get("containerStatuses", [])]
    for container, kind in containers:
        label = f"{kind} {container.get('name')}"
        logs = f"kubectl logs {name} -n {ns} -c {container.get('name')}"
        waiting = container.get("state", {}).get("waiting") or {}
        ended = container.get("lastState", {}).get("terminated") or container.get("state", {}).get("terminated") or {}
        restarts, reason = container.get("restartCount", 0), waiting.get("reason", "")
        if reason in ("ErrImagePull", "ImagePullBackOff", "InvalidImageName"):
            found.append(("HIGH", f"pod/{name}", f"{label}: {reason}, image {container.get('image')}", describe))
        elif reason in ("CreateContainerConfigError", "CreateContainerError", "RunContainerError"):
            found.append(("HIGH", f"pod/{name}", f"{label}: {reason}: {waiting.get('message', '')[:160]}", describe))
        elif ended and (restarts or reason == "CrashLoopBackOff") and not (kind == "init container" and ended.get("exitCode") == 0):
            code = ended.get("exitCode")
            why = "OOMKilled, out of memory" if ended.get("reason") == "OOMKilled" else EXIT_CODES.get(code, ended.get("reason", "unknown"))
            level = "HIGH" if reason == "CrashLoopBackOff" or ended.get("reason") == "OOMKilled" else "LOW" if container.get("ready") else "MEDIUM"
            found.append((level, f"pod/{name}", f"{label}: {why}, exit code {code}, {restarts} restarts", f"{logs} --previous --tail=100"))
        elif kind == "container" and phase == "Running" and not container.get("ready"):
            found.append(("MEDIUM", f"pod/{name}", f"{label}: runs, but is not ready", describe))
    for container in spec.get("containers", []):
        if not (container.get("resources", {}).get("requests") or {}).get("memory"):
            found.append(("LOW", f"pod/{name}", f"container {container.get('name')}: no memory request, so it is removed first when the node is full", describe))
    return found


def check_services(services, slices, pods, ns):
    found = []
    for service in services:
        name, selector = name_of(service), service.get("spec", {}).get("selector")
        if not selector or service.get("spec", {}).get("type") == "ExternalName":
            continue
        good = bad = 0
        for item in slices:
            if item.get("metadata", {}).get("labels", {}).get("kubernetes.io/service-name") == name:
                for endpoint in item.get("endpoints") or []:
                    if endpoint.get("conditions", {}).get("ready") is False:
                        bad += 1
                    else:
                        good += 1
        command = f"kubectl get endpointslices -n {ns} -l kubernetes.io/service-name={name}"
        if good and bad:
            found.append(("MEDIUM", f"service/{name}", f"{good} of {good + bad} addresses are ready", command))
        elif not good:
            wanted = ",".join(f"{k}={v}" for k, v in sorted(selector.items()))
            fits = [p for p in pods if all(p.get("metadata", {}).get("labels", {}).get(k) == v for k, v in selector.items())]
            why = f"{len(fits)} pods fit the selector, but none is ready" if fits else f"no pod has the labels {wanted}"
            found.append(("HIGH", f"service/{name}", f"has no ready address: {why}", f"kubectl get pods -n {ns} -l {wanted}"))
    return found


def check_rest(data, ns):
    found = []
    for item in data.get("deployments") or []:
        for condition in item.get("status", {}).get("conditions", []):
            if condition.get("type") == "Progressing" and condition.get("reason") == "ProgressDeadlineExceeded":
                found.append(("HIGH", f"deployment/{name_of(item)}", "the rollout is stuck", f"kubectl rollout history deployment/{name_of(item)} -n {ns}"))
            if condition.get("type") == "ReplicaFailure" and condition.get("status") == "True":
                found.append(("HIGH", f"deployment/{name_of(item)}", f"cannot create pods: {condition.get('message', '')[:200]}", f"kubectl describe replicaset -n {ns}"))
    for item in data.get("persistentvolumeclaims") or []:
        if item.get("status", {}).get("phase") in ("Pending", "Lost"):
            found.append(("MEDIUM", f"pvc/{name_of(item)}", f"is {item['status']['phase']}", f"kubectl describe pvc {name_of(item)} -n {ns}"))
    for item in data.get("nodes") or []:
        for condition in item.get("status", {}).get("conditions", []):
            kind, value = condition.get("type"), condition.get("status")
            if (kind == "Ready" and value != "True") or (str(kind).endswith("Pressure") and value == "True"):
                level = "HIGH" if kind == "Ready" else "MEDIUM"
                found.append((level, f"node/{name_of(item)}", f"{kind} is {value}: {condition.get('message', '')[:140]}", f"kubectl describe node {name_of(item)}"))
    return found


def check_events(events, known, ns):
    """Warnings about objects that nothing else has reported, joined by reason."""
    groups = {}
    for event in events:
        thing = event.get("involvedObject") or event.get("regarding") or {}
        target = f"{str(thing.get('kind', '?')).lower()}/{thing.get('name', '?')}"
        if event.get("type") == "Warning" and target not in known:
            count = event.get("count") or (event.get("series") or {}).get("count") or 1
            old = groups.get((target, event.get("reason")), (0, ""))
            groups[(target, event.get("reason"))] = (old[0] + count, event.get("message") or event.get("note") or "")
    return [("LOW", target, f"{reason} ({count} times): {message[:160]}", f"kubectl get events -n {ns} --field-selector involvedObject.name={target.split('/')[1]}")
            for (target, reason), (count, message) in groups.items()]


def triage(data, ns):
    pods = data.get("pods") or []
    found = [problem for pod in pods for problem in check_pod(pod, ns)]
    if data.get("services") is not None and data.get("endpointslices") is not None:
        found += check_services(data["services"], data["endpointslices"], pods, ns)
    found += check_rest(data, ns)
    found += check_events(data.get("events") or [], {f[1] for f in found if f[0] != "LOW"}, ns)
    return sorted(found, key=lambda f: (ORDER[f[0]], f[1]))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("-n", "--namespace", default="default")
    parser.add_argument("--context", default="", help="cluster to read. Without it, the current one")
    parser.add_argument("--from-dir", default="", help="read saved JSON files instead of a cluster")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    data, missing = {}, {}
    for kind in KINDS:
        items, error = read_folder(kind, args.from_dir) if args.from_dir else read_cluster(kind, args.namespace, args.context)
        data[kind] = items
        if error:
            missing[kind] = error
    if data["pods"] is None:
        print(f"Could not read the pods: {missing['pods']}", file=sys.stderr)
        return 2
    found = triage(data, args.namespace)
    if args.json:
        keys = ("level", "object", "problem", "next")
        print(json.dumps({"problems": [dict(zip(keys, f)) for f in found], "not_read": missing}, indent=2))
    else:
        for level, target, problem, command in found:
            print(f"{level:7} {target}  {problem}\n        next: {command}")
        for kind, error in missing.items():
            print(f"NOT READ {kind}: {error}")
        print(f"\n{len(data['pods'])} pods, {len(found)} findings, {len(missing)} parts not read")
        if not found and not data["pods"]:
            print("There are no pods here. Is this the right namespace and cluster?")
    if any(f[0] != "LOW" for f in found):
        return 1
    return 3 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
