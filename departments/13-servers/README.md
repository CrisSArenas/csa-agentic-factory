# 13 Servers

Servers, containers, clusters, directories and backups. Everything can be built again from files, and everything was brought back at least once.

**Something is broken right now?** Linux: `linux-troubleshooting`. Windows: `windows-server`. Pods: `kubernetes-troubleshooting`. Something was deleted: stop writing to it, then `backup-and-restore`.

| You want to | Use |
|---|---|
| Find out why a Linux server is slow, full or dead | `linux-troubleshooting` |
| Set up or take over a Linux server | `linux-server` |
| Make it hard to break into | `linux-hardening` |
| Run or repair Windows servers | `windows-server` |
| Repair logins, policies, replication, and have fewer powerful accounts | `active-directory` |
| Repair pods and services | `kubernetes-troubleshooting` |
| Plan a cluster, or find out that you need none | `kubernetes-design` |
| Build small and safe images | `container-images` |
| Describe infrastructure as code, and read plans | `terraform-modules` |
| Change many servers in waves | `ansible-automation` |
| Put a program online, understand 502 and 504 | `web-server` |
| Bring back what was lost, and prove it before | `backup-and-restore` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the linux-troubleshooting skill. The server is slow since TIME. Save the evidence before any restart.

> Use the kubernetes-troubleshooting skill. This pod restarts again and again. Only read.

> Use the terraform-modules skill. Read this plan, and explain every line that replaces or deletes something.

> Use the backup-and-restore skill. What do we have, when was it restored the last time, and by whom?

## The agents

| Agent | Job |
|---|---|
| `infrastructure-lead` | Leads work on servers, containers, clusters, directories and backups: finds where a problem belongs, splits projects between the specialists, and decides waves, windows and the way back. |
| `ansible-specialist` | Writes Ansible playbooks and roles that can run twice without a change, and rolls changes over many servers in safe waves. |
| `backup-recovery-specialist` | Plans backups and recovery for servers, files, clusters and cloud services, and proves them with timed restores. |
| `container-specialist` | Builds and repairs container images and small container setups: Dockerfiles, stages, cache, base images, registries, scanning, signing, Compose and Podman. |
| `kubernetes-specialist` | Designs, runs and repairs Kubernetes clusters and workloads on EKS, AKS, GKE or own machines. |
| `linux-server-specialist` | Builds, hardens, runs and repairs Linux servers. |
| `terraform-specialist` | Writes and reviews infrastructure as code with Terraform and OpenTofu, and reads plans before they do damage. |
| `windows-server-specialist` | Runs and repairs Windows Server and Active Directory: services, updates, IIS, file shares, clusters, domain controllers, replication, group policies, accounts and privileged access. |

## Scripts

All are plain Python without extra packages, and they only read:

| Script | Question |
|---|---|
| `linux_look.py` | What is short on this machine: processor, memory, disk? |
| `triage.py` | What is wrong in this namespace, and where do I look first? |
| `plan_check.py` | Which lines of this Terraform plan are dangerous? |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `BACKUP-LIST.csv` | `backup-and-restore` |
| `SERVER-PAGE.md` | `linux-server` |

## Install only this department

In Claude Code:

```
/plugin install csa-servers --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
