---
name: kubernetes-troubleshooting
description: "Finds why something on Kubernetes does not run, does not answer or keeps restarting, and proves the cause before changing anything. Use for CrashLoopBackOff, OOMKilled, Pending, ImagePullBackOff, failing probes, services without endpoints, DNS problems, NotReady nodes, stuck rollouts, or when an app in a cluster is down or slow."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Kubernetes troubleshooting

Kubernetes almost always tells you what is wrong. It tells you in the status, the events and the last log of the container that died. So read before you restart, because a restart deletes half of the evidence.

## When to use

- A pod does not start, restarts, or is not ready
- A service does not answer, or only sometimes
- A rollout is stuck, or a node has a problem
- Not for designing a new cluster. Use `kubernetes-design`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `get`, `describe`, `logs`, `events`, `top`, `auth can-i`, `rollout status`, `rollout history` | `delete`, `apply`, `edit`, `patch`, `scale`, `rollout restart`, `rollout undo`, `drain`, `cordon` |
| `--dry-run=server`, `diff` | `exec` and `debug` in production: they can change things and show secrets |

Check where you are before every session. The wrong cluster is the most expensive mistake here:

```
kubectl config current-context
kubectl auth can-i --list -n NAMESPACE
```

Write `--context` and `-n` in every command that changes something.

## Steps

### 1. Describe the problem in one line

What does not work, for whom, since when, and what changed just before? Look at the last change first:

```
kubectl rollout history deployment/NAME -n NS
kubectl get events -n NS --sort-by=.lastTimestamp
```

Events are kept for **one hour** by default. If the problem is older, they are gone. Save them now.

**Are users affected right now, and did it begin with a release?** Propose going back first (`rollout undo`), and look for the cause after that. Save logs and events before you do it.

### 2. Take a picture of everything

```
python scripts/triage.py -n NS
```

The script reads pods, events, services, endpoints and nodes. It changes nothing. It sorts what it finds by importance and gives the next command for each. Without Python, use:

```
kubectl get pods -n NS -o wide
kubectl describe pod POD -n NS
kubectl logs POD -n NS --all-containers --previous --tail=100
```

`--previous` shows the container that died. Forgetting it is the most common mistake in this work.

### 3. Find the layer

Go from top to bottom, and stop at the first "no":

```
1. Is the pod placed on a node?           no -> Pending            -> references/failures.md, part A
2. Did the image and volumes arrive?      no -> ImagePull, Creating -> part B
3. Does the container keep running?       no -> CrashLoop, OOM     -> part C
4. Is it ready?                           no -> probes             -> part D
5. Does the service know the pod?         no -> labels, endpoints  -> part E
6. Does the name resolve?                 no -> DNS                -> part F
7. Is the traffic allowed?                no -> network policy     -> part G
8. Does it arrive from outside?           no -> ingress, gateway   -> part H
   Many pods on one node are bad?            -> node               -> part I
```

Test from the inside to the outside: the process in the pod, the pod address, the service, the name, the ingress. The problem is between the last test that works and the first that fails.

### 4. Write two or three causes, and test them

For each one write what you would see if it were true. Then look. Example:

| Possible cause | If true, I would see | Found |
|---|---|---|
| Memory limit too low | `reason: OOMKilled`, exit code 137 | Yes, 4 times |
| Bad setting in the new version | Error in the first lines of `--previous` | No |

### 5. Repair the cause, in the source

- Change the file in git, chart or overlay. A repair made with `kubectl edit` is lost at the next release.
- Show the difference first: `kubectl diff -f FILE`
- One change at a time. Use [decisions](references/decisions.md) when there are several ways.

### 6. Prove it

```
kubectl rollout status deployment/NAME -n NS --timeout=5m
kubectl get pods -n NS -w
```

Ready is not enough. Check that restarts stay at the same number for longer than the time it took to fail before, and that a real request works.

### 7. Stop it from coming back

One of these: an alert on the sign you saw, a limit or probe that fits, a check in the build, or a line in the runbook.

## Done when

- The cause is one sentence, with the line of output that proves it
- The repair is in git, not only in the cluster
- A real request works, and the restart count stands still
- You wrote down what you did not check

## Common mistakes

- Deleting the pod to "see if it helps". It often helps for an hour, and the evidence is gone.
- Reading only the current log. The reason is in the `--previous` one.
- Making limits higher without asking why memory grows. A leak fills any limit.
- Removing the liveness probe because it restarts the pod. First ask why the app does not answer.
- Blaming the network before checking that the service has endpoints.
- Giving a debug pod full rights because it is faster.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | You know the sign and want cause, proof and repair |
| [references/decisions.md](references/decisions.md) | You must choose limits, probes, a rollback or a debug method |
| [references/example.md](references/example.md) | You want to see a complete case |
| `scripts/triage.py` | First look at a namespace. Read-only |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
