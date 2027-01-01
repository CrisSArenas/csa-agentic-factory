---
name: security-incident
description: "Leads through a suspected or confirmed attack: first hour, evidence, containing without warning the attacker, how far it reaches, removing, coming back, legal clocks, messages and review. Use for ransomware, a hacked account or server, leaked keys or customer data, a strange admin, malware, business email fraud, a supplier that was breached, or when somebody asks 'are we hacked?'"
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Security incident

Two reflexes do the most harm: switching everything off, and cleaning at once. The first destroys the traces, the second shows the attacker that he was seen, and leaves his second door open. So slow down for five minutes: **save, look, then cut off everything at the same moment**. Exception: if something is being encrypted or carried out right now, cut first.

## When to use

- Ransomware, strange accounts, malware, stolen keys
- Data of customers were visible or are gone
- Money was sent after a false mail
- A supplier reports a break-in
- "Something is strange here"
- No attack, only a fault: `incident`. Securing evidence in detail: `evidence-collection`

## Safety first

| Free to do | Needs a yes of the lead |
|---|---|
| Looking in central logs, writing down, calling people | Cutting off machines, accounts, network |
| | Each message to outside. Paying. Talking with the attacker |

Only on systems of your own organization. **Never** hack back. Do not write about it where the attacker may read: use another way for talking, if mail or chat could be affected. Secrets and personal data stay out of tickets.

## Steps

### 1. First ten minutes

1. Write down the time (UTC), who reported it, what exactly was seen
2. Name a lead and a writer
3. Is it going on **right now**: encryption, data going out, money? Then cut: take the network away, do not switch the machine off
4. New way for talking
5. Who must be called? List in [clocks](references/clocks.md)

### 2. How bad?

| | |
|---|---|
| 1 | Encryption, administrator of the domain or cloud, data of customers outside, money |
| 2 | One server or account taken over, no sign of spreading |
| 3 | Attempt, stopped, or one computer with simple malware |

If in doubt: the higher one.

### 3. Save before it is gone

Short-lived first: memory, connections, processes. Then logs with a short life (many cloud logs: 30 to 90 days, sign-ins 7 to 30): **export today**. Snapshots of disks. With checksum and name. See `evidence-collection`.

### 4. How far does it reach?

From the one known thing outwards: this account, this address, this file, this time. Where else? Table in [questions](references/questions.md). Look for: how did they get in, since when, what rights, what did they make (accounts, keys, rules, tasks), what did they read?

### 5. Plan the cut

List everything that the attacker holds. All doors **at the same time**: accounts, sessions, keys, tokens, machines, rules for forwarding. Who does what at which minute.

### 6. Cut

Take away the network, close accounts, end sessions, change secrets. Watch: does something try to come back?

### 7. Remove

Machines are built **new**, and not cleaned. Accounts of the attacker, keys, tasks, mail rules, apps with consent, changed policies. The way in is closed: otherwise, they are back on Friday.

### 8. Come back

In the planned order, into a clean place. Data from before the break-in, or checked. More watching for some weeks. See `backup-and-restore`, failures, D.

### 9. Clocks and messages

They run from the moment when you **know** it. The responsible person and a lawyer decide. Facts, no guesses. [Clocks](references/clocks.md).

### 10. Review

Within two weeks. How in, why not seen, what made it large, what made it long? At most seven tasks. And: which rule would have found it on the first day? `detection-rules`.

## Done when

- Way in, first time, reach and what was taken are known, or it is said openly that they are not
- All doors are closed, and it was watched for 30 days
- Duties to report were decided, in writing, by somebody who may
- Evidence has checksums and a place

## Common mistakes

- "It was only one computer", without having looked elsewhere.
- Changing the password, and leaving the sessions and app passwords.
- Discussing in the chat that the attacker reads.
- Restoring yesterday's backup, with the door in it.
- Waiting for certainty before calling the lawyer.
- Looking for somebody to blame. Who clicked and reported it at once has helped.

## Files

| Open | When |
|---|---|
| [references/playbooks.md](references/playbooks.md) | Ransomware, mailbox, key, server, supplier, money |
| [references/questions.md](references/questions.md) | How far does it reach? Where to look |
| [references/clocks.md](references/clocks.md) | Whom to tell, until when |
| [references/failures.md](references/failures.md) | What goes wrong in a case, and why he comes back |
| [references/example.md](references/example.md) | One mailbox, and what hung on it |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
