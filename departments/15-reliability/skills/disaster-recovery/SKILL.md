---
name: disaster-recovery
description: "Plans and practises how a company goes on and comes back when something large is gone: a region, a provider, all systems after ransomware, a building or key people. Use for disaster recovery and business continuity plans, RTO and RPO for the whole company, second region, DR tests, recovery order, audits such as ISO 22301, or the question what happens if our cloud account is closed."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Disaster recovery

A plan that was never practised is a wish. And most plans describe how **servers** come back, and not how the company goes on working until then. Both belong together: how do we live without it, and in which order does it return?

## When to use

- "What if our region, our provider, our building is gone?"
- After ransomware or a large loss, as preparation or as repair
- Customers, insurance or an audit demand a plan
- The yearly test
- For single systems and their copies: `backup-and-restore`. For single failures: `failure-testing`. An attack that is going on: `security-incident`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Interviews, lists, plans, games at the table | Each real switch, test with real data, messages |

Plans contain what an attacker likes most: order, accounts, telephone numbers, weak points. Few readers, and still reachable when everything is down.

## Steps

### 1. Ask the business

For each process, and not for each server: what if it does not work for an hour, a day, a week? Money, law, people, name. Who decides? One hour for each department. Result: a list in the order of pain. Most processes can wait longer than technology believes, and two or three much less.

### 2. Two numbers for each process

Back after (RTO), lost at most (RPO). With the price of it beside. And a third one: **how long can we do it by hand?** Paper, telephone, a list printed each morning.

### 3. What can happen?

Five are enough:

| | Typical |
|---|---|
| A region or data center is gone | Hours to days |
| **All systems encrypted or deleted** | Weeks. Backups attacked too |
| A provider closes the account, or goes bankrupt | Days to months |
| Nobody can get into the building, or many are ill | Weeks |
| The key people are not there | |

The second one is the most likely of them, and most plans only know the first one.

### 4. What needs what?

Draw it down to the ground. Process -> program -> database -> login -> names -> network -> account at the provider -> **the password for it**. Look for circles: the plan for recovery lies in the wiki, the wiki needs the login, the login needs ...

### 5. Choose a way for each level

Backup and build new, small copy that waits, both running. Prices and times are in [decisions](references/decisions.md). Different for each process. Not one for all.

### 6. The box

Outside of everything, reachable without the company login: plan, telephone list, contracts with numbers, keys for backups, emergency accounts, installation files, a clean laptop. In two places. Checked each quarter.

### 7. Write the plan

Short. Template in [plan](references/plan.md). Who declares the emergency? That is the most frequent gap: for an hour, nobody dares.

### 8. Practise

| | How often |
|---|---|
| At the table: "It is Monday, 7:00, and ..." | Each quarter, 90 minutes, **with the management** |
| One system in an empty place | Each quarter |
| The large one, with a clock, without the authors | Each year |

### 9. Repair the largest gap. One each quarter

### 10. Keep it alive

New system: does not go live without a line in the list. Person leaves: list changed on this day.

## Done when

- Each important process has numbers, signed by the department
- The large test was done in the last 12 months, and the real times stand beside the promised ones
- Somebody declared the emergency in a game within 15 minutes
- The box was opened by somebody who had never seen it, and everything in it worked

## Common mistakes

- A plan of 120 pages, made for the auditor.
- "We are in the cloud."
- RTO 4 hours for everything, because nobody was asked.
- The second region needs the first one: login, images, keys.
- The test was announced for weeks, and all experts were there.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Levels, second region, provider gone, what it costs |
| [references/plan.md](references/plan.md) | Template for the plan and the first 24 hours |
| [references/failures.md](references/failures.md) | Why plans do not work |
| [references/example.md](references/example.md) | A game at the table, Monday 7:00 |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
