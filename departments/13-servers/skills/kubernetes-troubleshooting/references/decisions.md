# Decisions in Kubernetes troubleshooting

## Go back, or repair forward?

| Go back now | Repair forward |
|---|---|
| Users are affected, and it began with the release | Nobody is affected |
| The old version still works with today's data | The data was changed, and the old version cannot read it |
| You do not know the cause yet | The cause is proven, and the repair is small |

Before you go back: save events, logs and the YAML of a broken pod. After that:

```
kubectl rollout history deployment/NAME -n NS
kubectl rollout undo deployment/NAME -n NS --to-revision=N     # changes
```

If a tool such as Argo CD or Flux manages the app, go back **in git**. Otherwise the tool brings the broken version back within minutes.

## Requests and limits

| Setting | What it really does | Good start |
|---|---|---|
| Memory request | Reserves room on a node | The highest normal use over two weeks |
| Memory limit | Above it, the container can be killed | The same as the request for important apps |
| Processor request | A fair share when the node is busy | The use in the busiest normal hour |
| Processor limit | Makes it wait, even if the node is free | Often none for apps that answer users. Use one where neighbors must be protected |

**Who is removed first when a node is full?**

| Class | How you get it | Order |
|---|---|---|
| BestEffort | No requests and no limits | First |
| Burstable | Some requests | Next, especially those above their request |
| Guaranteed | Requests equal limits, for processor and memory in every container | Last |

Databases and queues should be Guaranteed.

## Which probe?

```
Does the app need longer than about 20 seconds to start?  -> startup probe
Can it be alive, but not able to serve right now?         -> readiness probe
Can it hang so that only a restart helps?                 -> liveness probe
None of these is clear?                                   -> readiness only
```

Rules:

1. A liveness probe never tests a database or another service. Otherwise one slow database restarts everything.
2. Startup time = `failureThreshold` x `periodSeconds`. With 30 and 10, the app has 5 minutes.
3. Give `timeoutSeconds` more than the default of 1 when the app can be busy.

## How to look inside

| Situation | Use | Careful |
|---|---|---|
| The image has a shell | `kubectl exec` | You are in the real container |
| No shell, still running | `kubectl debug POD -it --image=busybox --target=CONTAINER` | Adds a container that stays in the pod until the pod ends |
| It crashes at once | `kubectl debug POD -it --copy-to=POD-debug --container=APP -- sh` | The copy can receive traffic if the labels fit. It can also write to the real database |
| The node itself | `kubectl debug node/NODE -it --image=busybox` | The whole disk of the node is at `/host`. Needs strong rights |

All of them **change** the cluster. Remove debug pods afterwards. Choose the smallest `--profile` that works: `restricted`, `baseline`, `general`, `netadmin`, `sysadmin`.

If you are refused, check which right is missing instead of asking for admin:

```
kubectl auth can-i update pods/ephemeralcontainers -n NS
```

## Restart: when is it the right answer?

It is right when all three are true: you saved the evidence, the cause is known, and a restart really removes it (for example, a secret is read only at the start). Then use `kubectl rollout restart deployment/NAME -n NS`, which replaces the pods one after another. Deleting pods by hand can take all of them away at once.

## Version check

`kubectl` may be one minor version older or newer than the cluster. A larger difference gives strange errors: `kubectl version`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
