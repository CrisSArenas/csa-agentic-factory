---
name: evidence-collection
description: "Secures traces of an attack or misuse so that they can be trusted later: order of volatility, memory, disks, cloud logs, mailboxes, containers, checksums, chain of custody and a common timeline. Use before cleaning or rebuilding a compromised machine, when logs are about to expire, for forensic images, preserving cloud audit logs, building a timeline, or when evidence may go to police, insurance or court."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Evidence collection

Evidence has two enemies: time, which deletes it, and helpful people, who change it. So collect what disappears first, touch as little as possible, and write down who did what and when. Nobody knows on the first day if it will go to court. Collect as if it will.

## When to use

- Before a machine is switched off, cleaned, built new
- Logs will soon be deleted by their time limit
- Somebody asks: "what exactly happened, in which order?"
- Police, insurance, court, personnel department may be involved
- For leading the case: `security-incident`

## Safety first

| Free to do | Needs a yes of the lead |
|---|---|
| Exporting central logs, snapshots in the cloud | Everything directly on the affected machine |
| Calculating checksums | Private devices, mailboxes of people: with a lawyer, perhaps the works council |

Only systems of your own organization, or with written permission. Evidence contains passwords, customers, private things: encrypted, few readers, a date for deletion. For court cases: call a specialist **before** you begin.

## Steps

### 1. Write first

Case number, who, where, time in UTC, and how far your clock is off. Then each step: command, result, checksum. A notebook is enough.

### 2. What disappears first?

| Order | | Lives |
|---|---|---|
| 1 | Memory, processes, connections, logged-in people | Until switched off, or minutes |
| 2 | Containers and functions | Minutes to hours |
| 3 | Logs on the machine, temporary files | Hours to days |
| 4 | Cloud and login logs | 7 to 90 days, often **30** |
| 5 | Disk | Until overwritten |
| 6 | Backups, central logs | Weeks to months |

Number 4 is forgotten most often. Look up the limit of each service on the first day, and export.

### 3. Isolate, do not switch off

Network away, power on. In the cloud: empty security group, **protection against deletion**, take it out of autoscaling (otherwise it is replaced and gone).

### 4. Collect

See [sources](references/sources.md). Rules:

- Copies, and never the original
- Write to another disk, and not to the affected one
- Tools from a clean place, not those of the machine
- Few commands, one after the other, each one written down

### 5. Checksum, at once

```
python3 scripts/evidence_log.py add case-042/ --who "L. Meyer" --source "srv-web-3, snapshot snap-0a1b"
python3 scripts/evidence_log.py verify case-042/
```

It writes SHA-256, size, time, person into a list in which each line protects the one before. Write the last value into your notebook, or send it to a second person.

### 6. Store

Encrypted, in a place where nobody can change it (lock on the storage). Work only with copies. A list: who has got what, when.

### 7. One timeline

All sources into one table, in **UTC**, with source and how sure. Look for holes: times without lines are a find too. See [timeline](references/timeline.md).

### 8. Say what it means, and what not

"Account X logged in at 8:14 from address Y" is a fact. "Mr. X did it" is not. Write facts, conclusions and gaps apart.

### 9. Later: delete

By a date that was agreed. With a note.

## Done when

- Everything that lives less than 90 days is exported
- `verify` finds no change
- A second person can repeat each conclusion with the files
- The gaps are in the report

## Common mistakes

- Restarting, "to see if it is still there".
- Logging in with the administrator of the domain: the attacker collects it.
- Copying files normally: times change.
- Running a virus scanner over the evidence.
- Times from five zones in one table.
- Evidence in the common folder of the department.

## Files

| Open | When |
|---|---|
| [references/sources.md](references/sources.md) | Windows, Linux, cloud, mail, containers, network |
| [references/timeline.md](references/timeline.md) | Times, zones, joining, holes |
| [references/failures.md](references/failures.md) | What makes evidence worthless |
| [references/example.md](references/example.md) | The hour that was missing |
| `scripts/evidence_log.py` | Checksums and a list that shows each change |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
