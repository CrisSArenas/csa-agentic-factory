---
name: detection-rules
description: "Writes, tests and cares for rules that notice attacks: from a behavior to the log field, Sigma, KQL or SPL, false alarms, tests with harmless imitation, tuning, coverage with MITRE ATT&CK, and rules as code. Use for new alerts in a SIEM or EDR, rules that never fire or always fire, converting Sigma rules, noisy detections, or after an incident that nobody noticed."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Detection rules

A rule is a question to the logs, asked each few minutes: "Has somebody done this?" A good one asks for a **behavior** that an attacker can hardly avoid, and that is rare in your house. A bad one asks for an address that is different tomorrow. And a rule that was never triggered by purpose is only a hope.

## When to use

- New rules, after an incident or a new threat
- A rule is silent, or screams
- Sigma into the language of your system
- "What do we see at all?"
- For collecting logs: `security-logging`, `siem-setup`. For searching without a rule: `threat-hunting`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Writing, testing against old logs | A rule that wakes somebody, or that acts by itself (closing accounts) |
| | Imitating attacks, also harmless ones: with time, place, and the team informed |

Imitate only on own test systems, with harmless steps. Rules contain knowledge about your gaps: not in a public place.

## Steps

### 1. One sentence

"Somebody makes a rule for forwarding in a mailbox, shortly after a login from a new country." Who, what, where, why strange? Without this sentence, no rule.

### 2. Do we have the log?

Which source, which field, how late does it arrive, and is it complete? Look at **real** lines. If the log is missing: that is the task, and not the rule.

### 3. How often does it happen normally?

Ask the last 30 days. 0 to 3 a week: good as a rule. 400 a day: it is normal here. Then it needs a second condition.

### 4. Write it

As Sigma, if it should live in several systems. Otherwise directly. With everything that the person at night needs: [template](references/writing.md).

### 5. Exceptions, narrow

By account **and** machine **and** program, with a reason and an end date. Never "all administrators".

### 6. Trigger it on purpose

Do the harmless part of it, in a test system. Did it ring, how quickly, with the right fields? And two things that look similar and are harmless: did it stay silent?

### 7. What does the person do?

Three to five steps: what to look at, what speaks for harmless, when to call. No steps: no alarm.

### 8. Give it a weight

| | |
|---|---|
| Wakes somebody | Almost always real, and every hour counts |
| Morning | Mostly real |
| Collects points | Weak alone. Several for one account within a day: alarm |
| Only for looking | For hunts |

### 9. First silent

Two weeks without an alarm. Count. Then live.

### 10. Care for it

Each quarter: how often, how many real, triggered on purpose again? Programs rename fields, and the rule becomes silent **without an error**. Test by machine each week.

## Done when

- The rule rang on purpose, with time and proof
- Share of real ones is known, and above about 20% for those that wake somebody
- Somebody who did not write it solved an example with the steps
- Rule, test and steps are in git

## Common mistakes

- 600 ready-made rules, switched on, on the first day.
- Only "many failed logins". The successful one **after** it is missing.
- An exception for an account with a `*`.
- A rule for a tool's name. Renamed in a second.
- A green field in the ATT&CK table because **a** rule exists for it.

## Files

| Open | When |
|---|---|
| [references/writing.md](references/writing.md) | Template, Sigma, KQL, good conditions |
| [references/starter-set.md](references/starter-set.md) | The first 20 rules for a company |
| [references/failures.md](references/failures.md) | Silent, too loud, wrong |
| [references/example.md](references/example.md) | From the incident to the rule, and back |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
