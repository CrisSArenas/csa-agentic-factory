---
name: windows-server
description: "Sets up, patches, runs and repairs Windows Server: roles, services, file shares, IIS, Hyper-V, clusters, updates, events and PowerShell. Use when installing or moving a Windows server, for slow or hanging servers, a service that does not start, a failed Windows Update, blue screens, file server permissions, scheduled tasks, or remote management without clicking."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Windows Server

Windows servers are often kept alive by clicking, and that is the real problem: nobody can repeat it, and nobody can compare two of them. Everything that you click can be written in PowerShell. And Windows writes down almost everything that happens, if you ask the right log.

## When to use

- A new Windows server, a role, a move to a new version
- Slow, hanging, failed service, failed update, blue screen
- File shares and permissions, IIS, scheduled tasks
- Managing many servers
- For domains, logins and group policies use `active-directory`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading events, services, numbers, updates | Restarts, updates, changes in the registry, permissions on folders |
| `-WhatIf` for commands that offer it | `Remove-`, `Set-`, `Stop-` without having seen `-WhatIf` |

A snapshot of a virtual machine is fine for most servers, for some hours. For a **domain controller** or a database server it is not a backup.

## Steps

For a new server, take these seven. For a fault, go to the next part.

### 1. Is it necessary?

File shares, mail, web: often there is a service for it. If yes: **Server Core** (without the desktop) for roles that support it. Less to update, less to attack.

### 2. Build it from code

An image and an answer file, or the template of the cloud. Then PowerShell DSC, Ansible or the tool of your company. Names, time zone, features, disks, firewall: everything in a file.

```powershell
Install-WindowsFeature -Name Web-Server -IncludeManagementTools -WhatIf
```

### 3. Separate the disks

System, programs, data, logs. Data never on `C:`. Shadow copies for shares are a comfort for users, and not a backup.

### 4. Rights

- Administrators have a second account for it. It cannot read mail, and does not log in on normal computers.
- The password of the local administrator is different on each machine, and changes by itself (Windows LAPS).
- Services run with a managed account (gMSA). Nobody knows its password.
- No remote desktop from the internet. Never.

### 5. Updates

Monthly, in waves: test, then one of each redundant pair, then the rest. Write down the order of start for programs that depend on each other. Look at the **result**, and not only at "installed". See [decisions](references/decisions.md).

### 6. Watch

Disk, memory, processor, services that should run, age of the last backup, pending restart, certificates, and a few events (see [commands](references/commands.md)). Events go to a central place.

### 7. Prove it

Restart. Do all services start? Does the program answer to a real request? Then a second person builds it from the files.

## For a fault

1. What exactly, since when, for whom? What changed: `Get-HotFix | Sort InstalledOn -Descending | Select -First 5`, installed programs, group policy.
2. The events **around that minute**, and not the last 50 red ones. Red events exist on every healthy server.
3. Which resource is short? Processor, memory, disk, network. [Commands](references/commands.md).
4. The service itself: its log, its account, its dependencies.
5. Two causes, and what each would show. Test the cheap one.
6. Smallest repair, with a yes. Then the same numbers again.

## Done when

- The server can be built again from files, and somebody has done it
- After a restart, everything runs without a login
- Updates, backup and alerts were each seen working
- No person's account runs a service or a task

## Common mistakes

- A scheduled task with the account of a colleague. He changes his password, and it stops.
- "Everyone: full control" on the share, and trying to repair it with the rights of the folder.
- Restarting after each red event.
- Cleaning `C:\Windows\WinSxS` or `C:\Windows\Installer` by hand. Then nothing can be updated or removed.
- Switching off the firewall service. Switch off a profile if you must, and for minutes.
- Two network cards with two gateways.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | Service, update, disk, blue screen, share, task |
| [references/commands.md](references/commands.md) | PowerShell for the first ten minutes |
| [references/decisions.md](references/decisions.md) | Version, Core, updates, shares, high availability |
| [references/example.md](references/example.md) | A file server that lost its speed each Monday |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
