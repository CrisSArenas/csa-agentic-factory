# Rules for server work

## Who does what

| Need | Agent |
|---|---|
| Projects with several parts, waves, unclear problems | `infrastructure-lead` |
| Linux machines and web servers | `linux-server-specialist` |
| Windows servers and the directory | `windows-server-specialist` |
| Clusters and pods | `kubernetes-specialist` |
| Images, registries, Compose | `container-specialist` |
| Infrastructure as code, plans, state | `terraform-specialist` |
| The same change on many servers | `ansible-specialist` |
| Copies, restores, recovery plan | `backup-recovery-specialist` |

## Normal order

Look without changing -> save the evidence -> cause in one sentence -> plan, diff or `--check` -> owner says yes -> one system -> test -> waves -> numbers before and after -> git

## Rules that are never skipped

1. Before each command: which system is this? Production or test? Say its name.
2. Look first. Commands that only read come before all others.
3. Save the evidence before a restart.
4. No change of data without a backup that was restored once.
5. Show the plan, the diff or the list of targets, and get a yes for exactly this.
6. One, then some, then all. A test after each one.
7. Before changes at SSH, firewall, login: a second open session, and the console was tried.
8. What was done by hand in an emergency comes into code on the same day.
9. Signs of a stranger: change nothing, call `soc-lead`.
10. Secrets, state files and plan files never go into reports, chats or tickets.
11. Each alert reaches a person, and each system has an owner.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
