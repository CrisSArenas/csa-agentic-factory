---
name: backup-and-restore
description: "Plans, builds and proves backups of servers, files, clusters and cloud services that survive ransomware, mistakes and fire: what, how often, how long, where, who may delete, and restore tests with measured times. Use when setting up backups, choosing RPO and RTO, for 3-2-1, immutable storage, restic, Borg, Veeam, Velero or object lock, after data loss, or when nobody remembers the last restore test."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Backup and restore

Nobody wants a backup. Everybody wants a **restore**. So plan from the end: what must work again first, how quickly, and how much may be lost? And think of two enemies who are not a broken disk: a colleague with a tired finger, and a stranger with administrator rights, who deletes the backups **first**.

## When to use

- New servers, files, clusters, cloud services
- Somebody asks "do we have a backup?", and there is silence
- Protection against ransomware
- Something was deleted
- The yearly test
- For databases, use `database-recovery` too. It explains logs and points in time

## Safety first

| Free to do | Needs a yes |
|---|---|
| Listing, checking, restoring to a **new, separate** place | Restoring over something that exists |
| | Deleting old backups, changing the time they are kept, unlocking |

After data loss: **stop writing** to this disk or system. Each new file can cover an old one.

## Steps

### 1. What is worth what?

| Level | Example | May be lost (RPO) | Back after (RTO) |
|---|---|---|---|
| 1 | Orders, money, patients | minutes | 1 to 4 hours |
| 2 | Files of the teams, internal programs | 24 hours | 1 to 2 days |
| 3 | Can be made again | | a week, from code |

These numbers are decided by the **business**, with the price of each level beside it. An example is in [decisions](references/decisions.md).

Do not forget: the code and its settings, keys and secrets, DNS, the directory, mail and documents in cloud services, licenses, **and the backup system itself**.

### 2. 3-2-1-1-0

3 copies, on 2 different systems, 1 in another place, **1 that nobody can change or delete**, and 0 errors in the restore test.

### 3. A wall between

The system that is protected must not be able to delete its backups. So:

- An own account, in the cloud an own account for it alone
- Servers may **add**, and not delete. Or the backup system fetches
- The backup system is not a member of the domain
- A lock on the storage (object lock in compliance mode, or a tape in a cupboard)
- Second factor, other people, other passwords

### 4. Consistent

A copy of a file while somebody writes into it is worth nothing. Databases with their own way. Virtual machines with a snapshot that tells the programs before. Files from a snapshot of the file system.

### 5. Encrypt, and keep the key

Encrypted before it leaves the house. **The key lies somewhere else**, in two places, and one of them on paper in a safe. A backup without its key is random numbers.

### 6. How long?

Common: 14 days, 8 weeks, 12 months. Ransomware often waits for weeks before it shows itself. So at least 30 to 90 days of them locked. And some data **must** be deleted after a time: ask the person for data protection.

### 7. An alert for silence

Not "backup failed", because a dead machine sends nothing. But: "**no good backup for 26 hours**". And: suddenly half as large, or twice. And: 90% of all files changed since yesterday.

### 8. Restore, regularly

| How often | What |
|---|---|
| Each week, by itself | Random files and one server, compare checksums |
| Each quarter | A complete system, with a clock |
| Each year | The large one: everything is gone, in an empty place, by people who did not build it |

Write down the **time**. Then compare it with the RTO.

### 9. Write the page for the bad day

Order, who decides, where keys are, telephone numbers, the first five commands. **Printed.** The wiki is then down too.

## Done when

- For each system: level, last good backup, last restore with its time
- An account of a server tried to delete a backup, and **could not**
- Somebody else restored it with the page only
- The alert for silence was tried

## Common mistakes

- "We have RAID, replication, snapshots." All three copy a deletion at once, or live in the same house.
- "It is in the cloud, so it is safe." The provider protects its disks, and not your deletion.
- The backup disk is always connected, as drive `Z:`.
- 400 green mails each night, and nobody sees that one is missing.
- Testing one file, and being surprised that 40 TB need nine days.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Levels, tools, places, locks, cost, cloud services |
| [references/failures.md](references/failures.md) | Backup or restore does not work, after an attack |
| [references/example.md](references/example.md) | The test in which 9 hours became 4 days |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
