# Designs that fall over

Each one works on the first day. Look for them before production.

## A. One thing takes everything with it

| Design | What happens | See it before |
|---|---|---|
| All copies on one node or in one zone | It dies, and the service with it | `kubectl get pods -o wide`. Delete this node |
| 3 nodes, each at 85% | One dies: 255% for two nodes. Pods stay `Pending` | Requests added up, without the largest node |
| A webhook for policies runs in the cluster, with `failurePolicy: Fail`, one copy | It dies, and **nothing** can be started anymore, not even it | Switch it off in the test cluster, and try a release |
| DNS in the cluster has two copies on one node | All names are gone | Spread, and more copies for large clusters |
| The registry is down | A node dies, and the new pods cannot load their image | Copy of the images, `IfNotPresent` |
| Everything starts again at the same moment | After a power cut, all ask the database at once | Cold start in the test cluster |

## B. Upgrades that do not work

- A `PodDisruptionBudget` with `minAvailable: 1` and **one** copy: the node can never be emptied. The upgrade hangs.
- An API that does not exist in the new version, in a chart of 2022. Tools such as `pluto` or `kubent` find them. The cluster itself counts the use of old APIs too.
- An operator that does not know the new version. Read its table **before**.
- Going back is not planned for the control plane. So the way back is: a second cluster, or repair forward.

## C. Traffic

- Errors at each release: no `preStop`, no clean end. See `load-balancing`.
- Requests go through the zones, and cost money for each GB. Prefer the own zone (`trafficDistribution`), if the load is even.
- One long connection (gRPC) sticks to one pod. New pods stay empty.
- The client address is missing. `externalTrafficPolicy: Local`, and its price: uneven load.

## D. Scaling makes it worse

| Sign | Cause |
|---|---|
| More pods, and it gets slower | The narrow point is behind: database, API |
| Up and down each few minutes | Wrong number, or too short windows. `stabilizationWindowSeconds` |
| It grows by processor, and the program only **waits** | Take the length of the queue |
| It starts 90 seconds too late | New pods are slow to start. Smaller image, quicker start, reserve |
| The bill explodes at night | No limit at the top, and a job in a loop |

## E. Security that only looks like it

- Network policies exist, and the plugin does not support them. Test: try a connection that should be refused.
- Namespaces as a wall, and everybody may create pods with host paths.
- Secrets are only encoded in base64. Who may read them? `kubectl auth can-i get secrets --as=...`. Encryption in the store of the cluster on?
- Each pod gets a token for the API, and nobody needs it: `automountServiceAccountToken: false`.
- The CI has `cluster-admin`, and its key is in the settings of 30 projects.
- The metadata address of the cloud can be reached from pods. Then a pod has the rights of the node. Use the identity for pods, and close the address.

## F. Nobody can find out anything

- Logs only in the pod. Gone with it.
- Events only for an hour.
- 300 alerts from a ready-made package. Begin with ten.
- Labels are different in each team. Decide five for all: `app`, `team`, `env`, `version`, `part-of`.

## G. Too much platform

Signs: 40 tools, two people, and each upgrade needs three weeks. Write for each tool: who uses it, what happens without it, who updates it. Three empty answers: remove it.

## H. Recovery

"We have GitOps, so we can build everything again." True for programs. Not for: volumes, secrets that exist only in the cluster, certificates with limits at the authority, the load balancer address that a partner has allowed, and the GitOps tool itself. Practise it in an empty cluster. The first time takes a day.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
