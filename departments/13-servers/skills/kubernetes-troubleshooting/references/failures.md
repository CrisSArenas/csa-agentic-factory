# Kubernetes failures: sign, cause, proof, repair

Replace `NS`, `POD` and `NAME`. All commands here only read, unless it says **changes**.

## A. The pod is Pending

It has no node. The reason is always in the events: `kubectl describe pod POD -n NS`.

| The event says | Cause | Repair |
|---|---|---|
| `Insufficient cpu` or `memory` | The **requests** do not fit on any node. Real use does not matter here | Lower requests that are too high, or add nodes. Compare with `kubectl top pod` |
| `untolerated taint` | The node is reserved or has a problem | If reserved: another node pool or a toleration. If `not-ready`: go to part I |
| `didn't match Pod's node affinity/selector` | A label is missing, or the rule is too strict | `kubectl get nodes --show-labels` |
| `didn't match pod topology spread constraints` | It cannot be spread as demanded | More nodes in the missing zone, or `ScheduleAnyway` |
| `unbound immediate PersistentVolumeClaims` | The volume does not exist yet | `kubectl describe pvc`. Check the class name |
| `volume node affinity conflict` | The disk is in another zone than the free nodes | A storage class with `WaitForFirstConsumer`. The default, `Immediate`, creates the disk before it knows the node |
| No events at all | The scheduler does not run, or a quota stops the pod earlier | `kubectl get events`, `kubectl describe resourcequota -n NS`, and look at the ReplicaSet |

**No pod at all?** Look one level higher: `kubectl describe replicaset -n NS`. Quotas, admission rules and missing service accounts appear there.

## B. The image or volume does not arrive

| Sign | Cause | Proof |
|---|---|---|
| `ErrImagePull`, then `ImagePullBackOff` | Wrong name or tag, no login, or the registry cannot be reached | The event shows the exact answer of the registry: `not found`, `unauthorized` or `timeout` |
| `unauthorized` | The pull secret is missing in **this** namespace, or expired | `kubectl get pod POD -n NS -o jsonpath='{.spec.imagePullSecrets}'` |
| Works on some nodes only | Different processor type, or an old image with the same tag on the node | `kubectl get node -L kubernetes.io/arch`. Use a fixed digest, not `latest` |
| `ContainerCreating` for minutes | A volume or secret cannot be mounted | `FailedMount` in the events |
| `CreateContainerConfigError` | A ConfigMap, Secret or key does not exist | The event names it |
| `Multi-Attach error` | The disk is still held by the old node | Wait for the old pod to end. Only then think about a forced detach |

## C. The container does not stay alive

`CrashLoopBackOff` is not the cause. It only says: it died several times, and Kubernetes waits longer each time. The pause starts at 10 seconds, doubles, and ends at 5 minutes.

```
kubectl logs POD -n NS -c CONTAINER --previous --tail=200
kubectl get pod POD -n NS -o jsonpath='{range .status.containerStatuses[*]}{.name}{"  "}{.lastState.terminated.reason}{"  "}{.lastState.terminated.exitCode}{"\n"}{end}'
```

| Exit code | Meaning | Look at |
|---|---|---|
| 0 | It finished normally | A program that ends, in a Deployment. Use a Job, or keep it in the foreground |
| 1, 2 | The program stopped with an error | The last lines of the log |
| 126, 127 | The command cannot be run, or was not found | `command` and `args`, file rights, missing shell |
| 137 | Killed from outside (128 + 9) | Reason `OOMKilled`: memory. Otherwise it was too slow to stop, or a probe killed it |
| 139 | Crash in memory access (128 + 11) | Native library, wrong processor type |
| 143 | Asked to stop (128 + 15) | Normal during a rollout. Otherwise look who stopped it |

### OOMKilled

- **Prove:** reason `OOMKilled`. Then look at memory over days. Steps up and down with traffic mean that the limit is too low. A line that only goes up means a leak.
- **Know:** the kernel ends a process when the container uses more than its limit. For languages with their own memory manager, set that manager below the limit, for example 75% for Java.
- **Repair:** too low: raise the limit, and the request too. Leak: raise it only to win time, and repair the leak.
- **Trap:** files in an `emptyDir` with `medium: Memory` count as memory.

### It is slow, but not killed

A processor limit does not kill. It makes the container wait. Look for slow answers although the average use is low. Compare `container_cpu_cfs_throttled_periods_total` with all periods, if you have metrics.

## D. Running, but not ready

| Probe | When it fails |
|---|---|
| Startup | The container is restarted after all tries. Until it succeeds, the other two wait |
| Readiness | The pod gets no traffic. It is **not** restarted |
| Liveness | The container is restarted |

Defaults: every 10 seconds, 1 second to answer, 3 failures in a row. One second is short for an app under load.

| Sign | Cause | Repair |
|---|---|---|
| Restarts about 30 seconds after the start | Liveness begins before the app is ready | Add a startup probe. Do not make the liveness probe weaker |
| All pods become unready together | Readiness tests the database, and the database is slow | Readiness should test this app only |
| Ready, but users get errors | The probe asks an address that always says yes | Let it test what the app really needs to work |
| `connection refused` in the probe | Wrong port, or the app listens only on `127.0.0.1` | Listen on `0.0.0.0` |

## E. The service does not answer

```
kubectl get service NAME -n NS -o wide
kubectl get endpointslices -n NS -l kubernetes.io/service-name=NAME
kubectl get pods -n NS -l KEY=VALUE --show-labels
```

| Endpoints | Cause |
|---|---|
| None | The selector does not fit the labels, or no pod is ready |
| There, but refused | `targetPort` is not the port the app listens on |
| There, works sometimes | One of several pods is bad. Test each pod address |
| There, and everything fails | Network policy (part G), or the node network (part I) |

Use EndpointSlices. The old `Endpoints` list is deprecated.

## F. The name does not resolve

```
kubectl run dns-test -n NS --rm -it --restart=Never --image=registry.k8s.io/e2e-test-images/agnhost:2.39 -- nslookup kubernetes.default
```

This **changes** the cluster a little: it creates a pod and removes it. Ask first in production.

| Result | Look at |
|---|---|
| `kubernetes.default` fails too | Pods with the label `k8s-app=kube-dns` in `kube-system`, and their logs |
| Only your service fails | Name and namespace. From another namespace it is `NAME.NS` |
| Only outside names fail | The DNS servers of the nodes |
| It works, but slowly | `ndots:5`: a name with fewer than five dots is first tried with every cluster ending. End outside names with a dot |
| It times out in some pods | A policy for outgoing traffic that forgot DNS |

## G. A network policy blocks it

- Without any policy for a pod, everything is allowed.
- As soon as one policy selects a pod for one direction, only what is listed is allowed in that direction.
- Policies add up. There is no "deny" rule to search for.
- Both sides must allow it: outgoing at the sender, and incoming at the receiver.
- A policy that closes all outgoing traffic also closes DNS. Allow port 53 for UDP **and** TCP.
- Your network plugin must support policies. If not, they exist but do nothing.

```
kubectl get networkpolicy -n NS -o wide
```

## H. From outside it fails

| Answer | Usual cause |
|---|---|
| 404 from the ingress | No rule fits the host or path. Check the ingress class |
| 502 | It reached something that gave no valid answer: wrong port, or HTTP against HTTPS |
| 503 | No ready pod behind it. Go to part E |
| 504 | The app is too slow, or a network in between drops the traffic |
| Errors only during a release | The pod ends before the traffic stops coming. Add a short `preStop` wait, and close open requests on `SIGTERM`. The default time to end is 30 seconds |
| Certificate error | Wrong or expired secret, or a missing chain |

## I. The node has a problem

```
kubectl get nodes
kubectl describe node NODE
```

| Condition | Meaning |
|---|---|
| `Ready=False` or `Unknown` | The agent on the node does not report. After about 5 minutes, its pods are moved |
| `MemoryPressure` | Pods are evicted. Those without requests go first |
| `DiskPressure` | Images, logs or local files fill the disk |
| `PIDPressure` | Too many processes |

Evicted pods have the reason in `kubectl describe pod`. The repair is almost always honest requests, not larger nodes.

**Drain hangs?** A PodDisruptionBudget does not allow one pod less: `kubectl get pdb -A`. With one copy of a pod, and "at least one must run", it can never drain.

## J. The rollout is stuck

After 10 minutes without progress (default), the status says `ProgressDeadlineExceeded`. It does **not** go back by itself. Find the new pods, and go through this page from part A.

## Checked

2026-12-31, for the supported versions 1.36 to 1.38: [pod lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/), [resources](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), [debug services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/), [DNS](https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/), [network policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), [storage classes](https://kubernetes.io/docs/concepts/storage/storage-classes/), [taints](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/), [node pressure](https://kubernetes.io/docs/concepts/scheduling-eviction/node-pressure-eviction/), [deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), [API server settings](https://kubernetes.io/docs/reference/command-line-tools-reference/kube-apiserver/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
