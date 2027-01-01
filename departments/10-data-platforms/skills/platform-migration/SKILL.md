---
name: platform-migration
description: "Moves a warehouse or lake to another platform in waves, with proof that the numbers are equal and a way back until the end. Use when planning or rescuing a migration such as Redshift to Snowflake, Hadoop to Databricks, Teradata to BigQuery, SQL Server to Fabric, or when old and new reports show different numbers."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Platform migration

Copying the tables is the easy tenth of a migration. The rest is: what nobody uses anymore, SQL that means something else on the other side, people who must trust new numbers, and the courage to switch off the old system. Most migrations do not fail. They just never end, and you pay for two platforms.

## When to use

- Before the decision, to see what it really means
- To plan waves, tests and the switch
- When old and new numbers differ
- When a migration has been "almost finished" for a year
- Not for a new version of the same database. Use `database-lead`. Not for choosing the platform alone. Use `data-platform-lead`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Inventory, reading logs, translating SQL, tests in a new place | Each switch of a report or a job to the new side |
| Summaries of both sides | Copying personal data to a new region or provider |
| | Stopping, changing or deleting anything on the old side |

The old system stays the truth until its owner signs that the new one is. Nothing writes on both sides without a rule about who wins.

## Steps

### 1. Write why

One sentence, with a number: "save 30% of 1.2 million a year", "the contract ends in March", "the system cannot hold the next Christmas". It decides all later arguments. If nobody can write it, stop here.

### 2. Inventory from logs, not from memory

Query logs of at least 90 days, and one year for reports at the end of the year:

| For each table, report and job | Why |
|---|---|
| Last read, by whom, how often | Usually a large part is not read at all |
| Size, growth, change each day | Effort for copying |
| What it depends on, and what depends on it | Order of the waves |
| Personal data, law, contracts | May it move at all? |
| Procedures, functions, special features | This is the real work |

### 3. Retire first

Everything that nobody has read for a year: ask the owner, archive it, and do not move it. Each table that you do not move costs nothing to translate, test and run. This is the largest saving of the whole project.

### 4. Decide for each piece: move, translate or build new

See [decisions](references/decisions.md). Do not improve everything on the way. A migration **and** a new design at the same time means that no number can be compared.

### 5. Cut the waves

- Wave 0: one small, complete path from the source to a real report. With login, rights, schedule, alerts and cost. It finds 80% of the surprises. That share is a rule of thumb.
- Then by **business area**, and not by kind of object. After each wave, one group of people works only on the new side.
- The hardest one early, and not at the end.
- Each wave has an end date for the old side.

### 6. Translate, and do not trust the translation

Tools and models translate the syntax well. The meaning is your job: empty values, rounding, time zones, division of whole numbers, sorting of text. The list is in [failures](references/failures.md), part A.

### 7. Run both, and compare by script

Load both sides from the **same** source, for at least one complete business cycle. Make the same summary on both sides, for each table and day: rows, sums, different keys, smallest and largest date, empty values. Then:

```
python scripts/compare_results.py old.csv new.csv --tolerance sum_margin=0.01 --accepted accepted.csv
```

It reads two files, and ends with 0 only if everything is equal, close or accepted by name. Sometimes, the **old** side is wrong. Then the owner decides, and it goes into `accepted.csv` with the reason.

### 8. Switch

With a checklist, a time, a person who decides, and a way back that was **tried**. Switch the readers through one place, such as a view or a connection name, and not in 300 reports.

### 9. End it

- The old side first becomes read-only. Who complains? These are the forgotten users.
- After 30 to 90 days: last archive, test that the archive can be read, and then off.
- Cancel contracts, accounts, keys, network openings and jobs. Only then do you save money.

## Done when

- Each report has been signed by its owner on the new side
- The comparison was clean for a full cycle, or each difference has a reason and a name
- The old system is **off**, and the invoice shows it
- The sentence from step 1 is checked with real numbers

## Common mistakes

- Copying everything "to be safe", and carrying ten years of rubbish along.
- Comparing only the number of rows.
- No date for switching off. Two systems then cost more than one, for years.
- Moving the jobs, and forgetting the spreadsheets that are connected directly.
- The same rights for everyone on the new side, "for the time being".
- Counting on lower cost without a test with the real load.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Ways to move, order, parallel run, switch |
| [references/failures.md](references/failures.md) | Numbers differ, or the project is stuck |
| [references/example.md](references/example.md) | You want to see one wave from start to end |
| `scripts/compare_results.py` | Compare two summaries. Reads files, no connection |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
