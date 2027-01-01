---
name: snowflake-cost
description: "Finds where Snowflake credits go, cuts waste without slowing users down, and sets limits so that it stays fixed. Use when a Snowflake bill is high, grew suddenly, needs a forecast or a budget, or when someone asks about warehouse size, auto-suspend, expensive queries or storage cost."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Snowflake cost

Most Snowflake waste is not in bad SQL. It is in warehouses that run while nobody uses them, sizes nobody has checked, and work nobody reads. So look in that order.

## When to use

- The bill is high, or it grew and nobody knows why
- Before a new team, tool or AI feature starts using Snowflake
- Someone wants to change a warehouse size "to be safe"
- Not for one slow query that is not expensive. Use `sql-tuning`

## What you need

- A role that can read `SNOWFLAKE.ACCOUNT_USAGE`. Ask for the database roles `USAGE_VIEWER` and `GOVERNANCE_VIEWER`. Do not ask for `ACCOUNTADMIN`.
- The price of one credit from the contract. Without it, report credits, not money.
- One person who can say what each warehouse is for.

Everything in `scripts/` only reads. Running it uses a few credits itself, so use an X-Small warehouse.

## Steps

### 1. See where the money goes

Run `scripts/1_where_credits_go.sql`. It shows billed credits by service for the last 30 days and the 30 before.

- Is it **warehouses**? Go to step 2.
- Is it **serverless** (clustering, pipes, tasks, search, materialized views)? See "Serverless" in [failures](references/failures.md).
- Is it **AI services**? Resource monitors do not cover them. See [decisions](references/decisions.md).
- Did one day jump? Find what started on that day before you look at anything else.

Look at the two or three largest lines only. They are usually most of the bill.

### 2. Find idle time

Run `scripts/2_idle_time.sql`. Idle is what you paid for a warehouse minus what its queries used.

| Idle share | Meaning |
|---|---|
| Under 20% | Healthy |
| 20% to 50% | Check auto-suspend, and the rhythm of the work |
| Above 50% | Almost always a setting. Fix this first, because nobody will notice any change in speed |

These limits are a rule of thumb, not an official number.

### 3. Find the expensive work

Run `scripts/3_expensive_queries.sql`. It groups queries that differ only in their values, so a small query that runs 50,000 times becomes visible.

For each of the top ten, ask in this order:

1. **Does anyone need it?** Ask the owner. Deleting is the best tuning.
2. **Does it need to run this often?** Every 5 minutes for a report read once a day?
3. **Does it read too much?** Run `scripts/5_reads_too_much.sql`.
4. **Only then:** can the SQL be better?

### 4. Check the sizes

Run `scripts/4_warehouse_fit.sql`. Each size up costs twice as much per hour. So a larger size is free only when the work ends in half the time.

- Much data spilled to **remote** storage: the warehouse is too small for that query, or the query is too large. Split the work first.
- Queries wait in line, and there is no spilling: you need more **clusters**, not a larger size.
- No spilling, no waiting, short queries: try one size smaller.

Change one warehouse at a time, and compare a full week.

### 5. Look at storage

Run `scripts/6_storage.sql`. Storage is often a small part of the bill, so skip this if step 1 says so. Look for large tables where old versions and fail-safe are bigger than the table itself.

### 6. Write the plan and get a yes

For each change write: what, saving in credits, risk for users, the way back, and who decides. Sort by saving against risk. See the [example](references/example.md).

**These need the owner's approval:** all `ALTER WAREHOUSE`, monitors that suspend, lower retention, and stopping any job.

### 7. Make it stay

- A timeout on every warehouse. The default is **2 days**, so one forgotten query can run all weekend.
- A resource monitor for warehouses, and a **budget** for everything else. Neither covers all cases alone.
- A tag for owner and team on each warehouse, and a query tag for each tool.
- One short look each week at step 1. Put the date in someone's calendar.

### 8. Prove the saving

Compare the same weekdays before and after, with the same amount of work. Report credits, and if users were slower. Saving 20% while the work also dropped 20% is not a saving.

## Done when

- The largest lines of the bill have a name, an owner and a reason
- Each change has a measured result, or was undone
- Timeout, monitor and budget exist, and a test message reached a person
- What you did not look at is written down

## Common mistakes

- Starting with the slowest query instead of the most expensive one.
- Setting auto-suspend to a few seconds everywhere. Each start costs at least 60 seconds, and the local cache is gone.
- Making a warehouse smaller while it spills. It gets slower and more expensive.
- Believing that a resource monitor protects the whole account. It does not see serverless and AI.
- Judging today's numbers. The views are late by up to several hours, so leave out the last day.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You must choose a size, a suspend time, a warehouse type or a control |
| [references/failures.md](references/failures.md) | You see a sign and want the cause and the repair |
| [references/example.md](references/example.md) | You want to see a finished plan |
| `scripts/*.sql` | You need the numbers. They need a Snowflake account |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
