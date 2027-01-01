---
name: kubernetes-design
description: "Decides if Kubernetes is needed, and designs clusters and workloads that survive a lost node, a bad release and a curious neighbor: size, zones, namespaces, requests, autoscaling, rollouts, policies, upgrades and cost. Use when planning a cluster on EKS, AKS, GKE or your own machines, writing Deployments or Helm charts for production, multi-tenancy, GitOps, or an upgrade."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Kubernetes design

Kubernetes is a very good answer to a question that many teams do not have. It can run hundreds of services for many teams, and it costs the time of people who know it. So the first step is honest: how many services, how many teams, and who is called at night?

## When to use

- "Should we use Kubernetes?"
- A new cluster, or a second one
- Workloads for production: Deployments, charts, rollouts
- Several teams or customers in one cluster
- An upgrade, or a cost that is too high
- For something that is broken now, use `kubernetes-troubleshooting`

## Do you need it?

| You have | Better |
|---|---|
| 1 to 5 services, one team | A container service (Cloud Run, Azure Container Apps, Amazon ECS Express Mode), or two servers |
| Static pages, functions | A platform for that |
| Many services, several teams, common rules | Kubernetes, managed by a cloud |
| Law or machines demand your own house | Kubernetes, with at least two people who know it well |

Managed, if it is possible at all. Running the control plane by yourself brings nobody a customer.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Design, `--dry-run=server`, `kubectl diff`, policies in reporting mode | Upgrade, new policies that refuse, changes to networking or storage |
| | Anything in production by hand. Changes go through git |

## Steps

### 1. How many clusters?

At least two: one where you may break things, and production. Then: another one for each region, and for things that must be strictly separate. Not one for each team. See [decisions](references/decisions.md).

### 2. Three things that cannot be changed later

Addresses for nodes, pods and services (`ip-planning`), the network plugin (must support policies), and the region with its zones. Decide them in peace.

### 3. Nodes

- Three zones. At least two groups: small for the system, and larger for programs.
- Let them be replaced, and never repaired. A minimal system for containers.
- The node that is lost must be carried by the others: with 3 nodes, each may be filled to 66% at most. With 10, to 90%.

### 4. Namespaces, rights and limits

One for each application and stage. In each one: a quota, default values for requests, a network policy that closes everything, and the pod security level `restricted` or `baseline`. People get rights by group, in their own namespace.

### 5. A workload for production

| Point | Why |
|---|---|
| 2 or 3 copies, spread over zones (`topologySpreadConstraints`) | A zone may die |
| Requests from measurements. Memory limit = request | The scheduler can plan honestly |
| Startup, readiness, and liveness only with a reason | See `kubernetes-troubleshooting` |
| Ends cleanly on `SIGTERM`, `preStop` wait of some seconds | No errors during a release |
| `PodDisruptionBudget` that **allows** one to go | Otherwise, no node can be emptied |
| Not as root, read-only file system, no extra rights | After a break-in, less is possible |
| Image with a digest, from your own registry | The same thing tomorrow |
| `maxUnavailable: 0`, and a sensible `progressDeadlineSeconds` | A bad release stops early |

### 6. Git is the truth

Argo CD or Flux bring what is in git into the cluster. Nobody writes by hand. A difference is an alert. Secrets: only references in git (External Secrets, or the store of the cloud).

### 7. Traffic

New things: Gateway API. The project recommends it, and the old Ingress API gets no new functions. Certificates by themselves. A policy for outgoing traffic too.

### 8. See it

Numbers of nodes, pods and programs, logs outside of the cluster, events stored (they are gone after an hour), and alerts for **users' pain**: errors, slow answers. Not for each restarted pod.

### 9. Upgrades are normal

Three minor versions are supported, and each one for about a year. So at least twice a year, and better every third month. Test cluster first. Look for APIs that are going away. Control plane first, then the nodes, group by group.

### 10. Prove it

On a normal day: delete a node. Close a zone. Release a broken version. Restore a namespace with its data into an **empty** cluster. Count the errors that a user sees.

## Done when

- The four tests were done with numbers
- A new cluster can be built from git, and somebody did it
- Each namespace has limits, policies and an owner
- The next upgrade has a date

## Common mistakes

- Kubernetes for one website.
- Databases in the cluster, without anybody who knows operators, storage and backup.
- No requests. Then the cluster looks empty, and falls over.
- `cluster-admin` for all developers.
- 40 additional tools in the first month. Each one wants updates.
- No upgrade for two years. Then three jumps at once.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Clusters, tenants, network, scaling, storage, releases, cost |
| [references/failures.md](references/failures.md) | Designs that fall over, and how to see it before |
| [references/example.md](references/example.md) | A platform for nine teams, with calculation |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
