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

Agents: `infrastructure-lead`, `linux-server-specialist`, `windows-server-specialist`, `kubernetes-specialist`, `container-specialist`, `terraform-specialist`, `ansible-specialist`, `backup-recovery-specialist`.

## Scripts

All are plain Python without extra packages, and they only read:

| Script | Question |
|---|---|
| `linux_look.py` | What is short on this machine: processor, memory, disk? |
| `triage.py` | What is wrong in this namespace, and where do I look first? |
| `plan_check.py` | Which lines of this Terraform plan are dangerous? |

## Install only this department

In Claude Code:

```
/plugin install csa-servers --marketplace CrisSArenas/csa-agentic-factory
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
