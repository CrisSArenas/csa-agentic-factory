---
name: security-logging
description: "Decides which security events are logged, with which fields, how long, where and protected against deletion, for login services, clouds, servers, laptops, networks and own applications. Use for 'what should we log', audit logs in an app, log retention, missing logs after an incident, expensive log volume, personal data in logs, Windows event and Linux audit settings, or requirements from ISO 27001, NIS2 or PCI."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Security logging

After each incident, the same sentence: "For this, we have no logs." And at the same time, the company pays for terabytes that nobody has ever read. Both have one cause: nobody asked **which question** a log should answer. So begin with ten questions, and not with "switch everything on".

## When to use

- New: what do we log, for how long?
- After an incident with gaps
- Audit log in an own program
- Too much, too dear, or with personal data
- Demands of an audit
- For the place where it all comes together: `siem-setup`. For logs of operation: `monitoring-stack`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading settings, counting, proposals | Switching on or off in production, changing times of keeping |
| | Logs about the behavior of employees: purpose, legal reason, perhaps the works council |

Never in logs: passwords, tokens, complete card numbers, health data, contents of messages.

## Steps

### 1. Ten questions

Who logged in, from where, with what? Who gave somebody rights? Who read or exported much? What ran on this machine? With whom did it talk? Who changed settings or switched off logs? What did the attacker do after the first step? For each question: which log answers it today? Try it with a real example.

### 2. Order

| First | Because |
|---|---|
| Login service, directory | Most attacks go through it |
| Administration of the cloud | Little volume, much value |
| Mail: rules, delegates, apps | |
| Laptops and servers: programs that run, by EDR | |
| VPN, remote access, devices at the edge | Common way in |
| Own programs: audit log | Only you can build it |
| DNS, proxy, firewall | More volume |
| Everything else | Only with a question |

### 3. Settings that are missing by default

Table in [sources](references/sources.md). Much of the most important is **off** at the beginning, or only kept for 7 to 30 days.

### 4. Fields

Each line answers: when (UTC, with milliseconds), who (account, and for whom it acts), what, on what, from where (address, device), with what result, and a number that connects it. One form for all: ECS or OCSF.

### 5. Own programs

Audit log as an own thing, separate from debugging. Table in [own-apps](references/own-apps.md).

### 6. Away from the machine, at once

Seconds, and not hours. To a place where the administrators of this machine cannot delete. Lock on the storage for the most important.

### 7. How long?

| | |
|---|---|
| Quick to search | 90 days |
| Cheap, can be fetched | 12 months, if law or contract do not say something else |
| After that | Delete. Really |

Attackers are often inside for weeks. 30 days are too short.

### 8. Clock

All by the same time source. UTC. Difference below a second.

### 9. Watch the silence

Alarm if a source sends nothing for an hour, although it normally does. And if logging is switched off.

### 10. Try it

Once a quarter: a harmless story is played (login, new right, export). Somebody who does not know it tells it again **from the logs**. What is missing is the next task.

## Done when

- The ten questions were answered with real lines
- An administrator of a server tried to delete its logs in the central place, and could not
- Each source has an owner, a time of keeping, and an alarm for silence
- No secrets: 100 lines of each source were read

## Common mistakes

- Only failed logins. The successful ones are more important.
- "We have it on the server." Which is now encrypted.
- Everything at level "debug" into the SIEM.
- A common account `admin`. The log says who, and nobody knows who.
- The address of the proxy instead of the visitor.
- Logs with names kept for five years "for safety".

## Files

| Open | When |
|---|---|
| [references/sources.md](references/sources.md) | What to switch on, system by system |
| [references/own-apps.md](references/own-apps.md) | Audit log in your own program |
| [references/failures.md](references/failures.md) | Holes, costs, personal data |
| [references/example.md](references/example.md) | Ten questions, four answers |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
