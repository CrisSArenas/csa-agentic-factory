# Windows Server decisions

## Which version, and how?

| Question | Answer |
|---|---|
| New server | The newest version that your programs support |
| Old version | Look at the end of support in the life cycle list of Microsoft. Plan a year before |
| Upgrade in place, or new? | New beside it, and move. In place only for simple servers, with a snapshot |
| Core or with desktop? | Core for domain controllers, DNS, file server, Hyper-V. With desktop if a program demands it |
| Standard or Datacenter? | By the number of virtual machines on the host. Datacenter also brings some storage and hotpatch functions. Calculate with the current licenses |

## Updates

| Wave | When | Who |
|---|---|---|
| 0 | Patch Tuesday + 1 | Test servers |
| 1 | + 3 | Unimportant ones, and one of each pair |
| 2 | + 7 | The rest |
| Emergency | Within 24 to 48 hours | If the hole is being used already, and the server can be reached |

These are common values. What must be in writing: who decides, how you go back, and how you check.

**Hotpatch** repairs without a restart for most months. Each quarter there is still one with a restart. Look up for which versions and with which contract it exists.

Domain controllers: never all in the same night.

## How do I manage many?

| Number | Way |
|---|---|
| 1 to 10 | PowerShell scripts in git, Windows Admin Center |
| 10 to some hundred | Ansible or DSC, group policies for settings, WSUS or a service for updates |
| More, or also outside | The tool of your company (Configuration Manager, Azure Arc) |

One thing for each setting. A group policy and Ansible that change the same value will fight each night.

Remote: PowerShell Remoting with Kerberos, or over SSH. Not CredSSP, because it leaves the password on the target. For helpers: an endpoint with few allowed commands (JEA).

## File server, or something else?

| Need | Choice |
|---|---|
| Offices work together in documents | SharePoint, OneDrive or similar |
| Large files, old programs, machines that need a drive letter | File server |
| Several sites | A file server at the largest, and synchronization with the cloud. Not DFS-R for files that several people change |
| Home folders | OneDrive |

And for each share: an owner from the **department**, who checks the list of people each year.

## It must not stand still

| Need | Choice |
|---|---|
| A broken machine, minutes are fine | Virtual machine on a cluster of hosts. It starts again somewhere else |
| Program knows two servers (web, DNS, domain) | Two of them, without a cluster |
| A database | The function of the database. See `sqlserver-specialist` |
| File server | A cluster, with a witness in a **third** place |

A cluster protects against a broken machine. Not against a wrong update, a deleted file, or a wrong configuration. And it must be tested: switch it over each quarter, in the daytime.

## Virtual machines

- Do not give more processors "to be safe". More than it needs makes it wait longer for the host.
- Dynamic memory: not for databases.
- Snapshots older than some days eat the disk, and make everything slow. An alert for that.
- The tools of the host are updated too.

## Accounts

| For | Kind |
|---|---|
| People | Normal account, and a second one for administration |
| Services and tasks | gMSA. New: delegated managed accounts in version 2025, after a look at the current advice of Microsoft on their safety |
| A program that can do neither | Its own account, 30 random characters, only on this server, not allowed to log in on a screen |
| Emergency | One, in an envelope, with an alert at each use |

## By policy, or on the server?

Rules for all belong into group policies: firewall, audit, password, updates. Things of one server belong into its code. Write into both, **why**.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
