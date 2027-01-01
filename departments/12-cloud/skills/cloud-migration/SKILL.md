---
name: cloud-migration
description: "Plans and runs the move of applications and data into a cloud, between clouds, or back: inventory, dependencies, the right way for each application, waves, data transfer, cutover and switching off the old place. Use for a data center exit, lift and shift, moving from AWS to Azure or Google Cloud, moving servers or databases, a migration business case, or a move that got stuck."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Cloud migration

A move does not fail because a server cannot be copied. It fails because of the things that nobody knew: the program that talks to a fax server, the address written into a partner's firewall, the person who leaves in March. So half of the work is **knowing**, and a quarter is **switching off**. The moving itself is the small rest.

(Shares from experience, and not from a study.)

## When to use

- Leaving a data center, a contract ends
- Changing or adding a cloud, a bought company
- Moving single applications or data
- A move that has been "at 80%" for a year
- For data platforms (warehouses) use `platform-migration`. For an unknown old server use `linux-server`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Inventory, measuring, plans, trial moves with copies | Cutover, changes of DNS, switching off |
| | Copying personal data to another country or provider. The person for data protection first |

The old system stays **intact** until the end date. No change of data on both sides at the same time.

## Steps

### 1. Why?

One sentence: contract ends on a date, hardware is old, quicker for the teams, price. The reason decides everything. "Contract ends in nine months" means: move simply, repair later. "Quicker for the teams" means: build some things new.

### 2. Inventory

For each application: owner, users, what it does, servers, data and size, connections (**measured** for four weeks, with month end), load, licenses, legal demands, how bad is a day without it. Measured, because every list from memory misses things.

### 3. For each application, one way

| Way | When |
|---|---|
| **Switch off** | Nobody needs it. Mostly 10 to 20% |
| Keep | Cannot or must not move now. With a date for the next look |
| Move as it is (rehost) | Hurry, or it will be replaced soon |
| Move with small changes (replatform) | Database into a managed service, program into a container. Often the best |
| Buy instead | Mail, tickets, files |
| Build new (refactor) | Only the few that bring money. And **after** the move, if there is hurry |

See [decisions](references/decisions.md).

### 4. First the base

Accounts, login, network, logs: `landing-zone`. The line to the old house, with a second one. Before the first application.

### 5. Groups and waves

What talks much with each other moves **together**. Otherwise, 5 ms become 30 ms, a thousand times for each page. First wave: two unimportant ones, with everything that the later ones need. Then small and regular: every two weeks.

### 6. Data

```
time = size / real speed.   20 TB over 1 Gbit/s at 70%: 2.6 days
```

Small: copy in the night of the move. Large: copy before, then only the changes. Very large, or a thin line: devices by mail. Compare afterwards: number, sums, samples.

### 7. Trial move

With a copy, with the real runbook, with a clock. Twice. Each surprise goes into the runbook.

### 8. The night

Runbook with time, step, person, check, and **one point of return** with a time: "by 3:00 all green, or we go back". One person decides, and does not work with their hands. Users know it. See [runbook](references/runbook.md).

### 9. Look for two weeks

Numbers before and after: speed, errors, cost. Log of the **old** place: who still comes?

### 10. Switch off

Off, 30 days of waiting, final backup, deleted, contract ended. Only now it is ready. Then make it smaller: nobody knows the right sizes before.

## Done when

- No connection to the old place for 30 days, and it is off
- Data were compared, with numbers
- The owner says: as good as before, or better. With the numbers from before
- Cost is as planned, or the difference is explained
- Backup, alarms and owner exist in the new place, and a restore was tried

## Common mistakes

- Moving everything as it is, and then being surprised by the bill.
- Building everything new, and after two years nothing has moved.
- No numbers from before. Then everybody feels that it is slower.
- Forgetting jobs, mail, printers, scanners, certificates.
- Paying for two places for a year, because nobody finishes the last 5%.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Ways, order, data, between clouds, back again |
| [references/runbook.md](references/runbook.md) | The plan for the night |
| [references/failures.md](references/failures.md) | What is forgotten, and a move that is stuck |
| [references/example.md](references/example.md) | 74 servers in eight months |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
