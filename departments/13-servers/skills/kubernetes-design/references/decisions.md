# Kubernetes design decisions

## One cluster or many?

| Reason | Separate cluster? |
|---|---|
| Test and production | **Yes.** An upgrade must be tested somewhere |
| Region, law | Yes |
| Customers who may not trust each other, and run their **own** code | Yes, or virtual clusters with strong walls |
| Teams of one company | No. Namespaces, quotas, policies |
| "Team B wants its own version" | No |

Each cluster costs: control plane, system programs, upgrade, alerts. Ten clusters need automation, or they will drift.

## How strict between tenants?

| Level | Means | Good for |
|---|---|---|
| Soft | Namespace, rights, quota, network policy, pod security `restricted` | Teams that trust each other |
| Middle | Plus own nodes for each tenant | Different sensitivity of data |
| Hard | Own cluster, or virtual machines around each pod (gVisor, Kata) | Strange code |

All containers on a node share one kernel. That is the limit of namespaces.

## Requests and limits

Measure for two weeks. Processor request: the use in a busy hour. Memory request and limit: highest normal use plus 20%. Processor limit: mostly none. Details are in `kubernetes-troubleshooting`, decisions.

And then **look again** each quarter. Typical: programs ask for four times of what they use. That is the largest part of the bill.

## What grows by itself?

| Tool | Changes | Take it for |
|---|---|---|
| HPA | Number of pods, by processor or your own number | Web services. Best with a number such as requests or length of a queue |
| KEDA | The same, by events, also to zero | Workers for queues |
| VPA | Size of a pod | Recommendations. Not together with HPA on the same value |
| Cluster Autoscaler, Karpenter | Nodes | Always in the cloud |

Limits at the top, always. A mistake in the code otherwise orders 400 nodes. And think of what stands **behind**: 200 pods with 20 connections each are 4,000 for the database.

Growing takes time: pod 10 to 60 seconds, new node 1 to 5 minutes. For sudden peaks: a reserve of pods with low priority that make room.

## Databases and other things with state?

| | Choice |
|---|---|
| A managed service exists | Take it |
| Cache that may be lost | In the cluster, fine |
| A database, with a good operator **and** a team that knows both | Possible. With restore, practised |
| "It is so easy with the chart" | No |

## How do releases work?

| Way | Good for |
|---|---|
| Rolling | Normal case. Old and new run at the same time: both must understand the data |
| Blue and green | Large jumps. Double the resources for an hour |
| A small share first (canary) | Many users, good numbers. Argo Rollouts or Flagger compare errors by themselves |

## Helm, Kustomize or plain files?

- Your own simple services: Kustomize, or plain files.
- Something for others, or with many switches: Helm.
- One **common** chart for all your services, with few switches, saves most of the work. With 150 switches, it becomes a language that nobody speaks.

Always look at the finished result (`helm template`), and check it in the build: format, policies, old APIs.

## Policies

`ValidatingAdmissionPolicy` is built in. Kyverno or Gatekeeper for more. First in reporting mode for two weeks, then refuse. Begin with five: no root, no `latest`, requests exist, only your registry, no host paths.

## Service mesh?

Only for a clear need: encryption with identity between **all** services, or traffic by percentage. It costs memory for each pod or node, and people. For "we want to see more", tracing in the programs is better.

## Cost

```
used / requested      goal: above 50%
requested / paid      goal: above 75%
```

First requests down to reality. Then fuller nodes (Karpenter). Then cheaper machines that may disappear, for everything that can be repeated. Then contracts for a year. In this order.

Show each team its number each month. Nothing works better.

## Checked

Checked on 2027-01-01: [production environment](https://kubernetes.io/docs/setup/production-environment/), [several zones](https://kubernetes.io/docs/setup/best-practices/multiple-zones/), [large clusters](https://kubernetes.io/docs/setup/best-practices/cluster-large/), [pod security levels](https://kubernetes.io/docs/concepts/security/pod-security-standards/), [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/), [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), [supported versions](https://kubernetes.io/releases/version-skew-policy/). The shares for cost are rules of thumb.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
