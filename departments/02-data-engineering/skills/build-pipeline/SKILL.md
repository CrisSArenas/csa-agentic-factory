---
name: build-pipeline
description: "Builds batch data pipelines that can run twice without harm: a promise with freshness and owner, raw data kept, date as an input, whole pieces replaced, checks before publishing, alerts for late and empty loads, recovery. Use for ETL or ELT jobs, daily loads, imports from files or APIs, jobs that duplicate rows after a retry, green jobs with wrong data, or replacing scripts that only one person understands."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Build pipeline

A pipeline works on the first day. The question is what happens on the day on which the source comes late, the job dies in the middle, and somebody presses "again" twice. Good pipelines are boring on that day: run once or five times, the result is the same. And they say loudly if they have brought **nothing**.

## When to use

- Data move regularly from one place to another
- Files, tables, interfaces -> warehouse or program
- After a repeat, rows are there twice
- Green, and the numbers are wrong
- A script under somebody's desk

Within seconds: `streaming`. Calculating the past anew: `backfill`. A platform in depth: `airflow-dags`, `dbt-project`, `databricks-jobs`, `snowflake-pipelines`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, building and trying with a copy | Writing into production for the first time |
| | Personal data into a new place, deleting, accounts for foreign systems |

## Steps

### 1. The promise

What arrives, how complete, until when, for whom, what if not, who repairs it at night? "Sales of yesterday, until 7:00, for the planning of deliveries. Comes late: last week's numbers are used." Written, agreed.

### 2. Look at real data

At least a week, and the strange days: weekend, month end, holiday, day of a release. Empty, doubles, times, new values. How do late changes come? More: [sources](references/sources.md).

### 3. Keep the raw thing

Exactly as it came, with time of arrival and name of the file. Never changed. With it, one can calculate everything anew.

### 4. The date is an input

`--date 2026-05-04`. Never `now()` in the logic. Then the job of last Tuesday runs again, and gives Tuesday.

### 5. Small steps with names

Raw -> clean -> joined -> for use. Each one can be looked at, and repeated alone.

### 6. Safe to run twice

Replace the **whole piece** of this date, in one transaction:

```sql
BEGIN;
DELETE FROM daily_sales WHERE sale_date = :run_date;
INSERT INTO daily_sales (sale_date, store_id, amount_cents)
SELECT sale_date, store_id, SUM(amount_cents)
FROM clean_sales WHERE sale_date = :run_date GROUP BY sale_date, store_id;
COMMIT;
```

Or merge by key. Never only append.

### 7. Count

Rows in = rows out + refused ones. The refused ones go into a table, with the reason. Not silently away.

### 8. Check, then publish

Into a side table, check (number, keys, sums, share of empty), then exchange in **one** step. Nobody ever sees half a day. `data-quality`.

### 9. When it fails

Repeat by itself two or three times with pauses, for network things. Then a message with: which day, which step, first error, what to do. And an alarm for "**has not run**" and "strangely few".

### 10. Practise it

Kill it in the middle. Run it twice. Empty file. Yesterday's file again. A new column. A day late. What happens?

## Done when

- The same date twice: table is equal, to the last cent
- Rows in = out + refused, for each run
- Broken input stops it with a clear sentence
- Somebody else has brought back a missed day, only with the page

## Common mistakes

- Green job, zero rows.
- "Give me everything since the last run", and the last run was wrong.
- Bad rows thrown away without counting.
- Time of arrival taken as the time of the event.
- Password in the script.

## Files

| Open | When |
|---|---|
| [references/sources.md](references/sources.md) | Files, databases, interfaces, late and deleted things |
| [references/patterns.md](references/patterns.md) | Full, by piece, merge, order, size |
| [references/failures.md](references/failures.md) | Missing, double, late, half |
| [references/example.md](references/example.md) | 43 stores, one file each night |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
