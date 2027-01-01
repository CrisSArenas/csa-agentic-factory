---
name: sql-tuning
description: "Makes slow or costly queries faster with proof: measured baseline, reading the plan, the largest wrong estimate, less work before more indexes, one change at a time, and a check that the result is still the same. Use when a query, report or page is slow, a warehouse bill rises, a query became slow overnight, an index is ignored, or an app sends hundreds of queries for one page."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# SQL tuning

A slow query does too much work: it reads too much, or does the same thing too often. The plan shows where. Almost all mistakes in tuning come from **not looking at the plan**: one adds an index, and the next one, and the query is still slow, and now writing is slow too. So: measure, look, one change, measure, and prove that the same thing comes out.

## When to use

- People wait, or a bill hurts
- Fast yesterday, slow today
- The index is there, and is not used
- One page, 300 queries
- A copy falls behind because of reports

A database in depth: `postgres-tuning`, `mysql-operations`, `sqlserver-operations`. Warehouse: `snowflake-cost`, `bigquery-cost`, `spark-tuning`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| `EXPLAIN` without running | `EXPLAIN ANALYZE` in production: it **runs** the query, also an `UPDATE` |
| Trying on a copy | New index, new settings, statistics on very large tables |

Time limit for your own trials: `SET statement_timeout = '30s';`

## Steps

### 1. Is this the right one?

Not the slowest, but the one with the largest **sum**: 40 ms times 2 million a day is more than 9 seconds once. List of the top ten: [plans](references/plans.md).

### 2. Keep the baseline

Result (number of rows, a check sum), time in the middle of several runs, blocks or bytes read, with **real** values and sizes. Blocks are more honest than time: the second run comes from memory.

### 3. Read the plan

From the inside outward. Three questions: where does most of the time go? Where do expected and real rows differ by more than ten times? What is read and then thrown away?

### 4. Less work, in this order

1. Is it needed at all? Each time? For everybody?
2. Fewer rows, earlier: filter before joining
3. Fewer columns. No `SELECT *`
4. Fewer repeats: one query instead of one for each row
5. Write it in a way that the index can be used: [rewrites](references/rewrites.md)
6. **Then** an index
7. Then: calculate it before, store the result
8. Then: larger machine

### 5. One change

Measure again, three times. Nothing gained? Take it back.

### 6. Same result?

```sql
(SELECT * FROM old_result EXCEPT ALL SELECT * FROM new_result)
UNION ALL
(SELECT * FROM new_result EXCEPT ALL SELECT * FROM old_result);   -- must be empty
```

`EXCEPT ALL` and not `EXCEPT`: otherwise doubles slip through. Try also: empty result, empty values, the largest customer.

### 7. What does it cost others?

Each index slows down writing and needs space. Is there one that it replaces?

### 8. Bring it in gently

Index without blocking: `schema-change`, locks. Look after one day with the same list as in step 1.

### 9. Write down

Before, after, why. Otherwise somebody "simplifies" it next year.

## Done when

- Measured with real sizes, before and after, in blocks or bytes
- Result is equal, proven
- The plan shows that the cause is gone
- Writing has not become noticeably slower

## Common mistakes

- Tried with a hundred rows.
- An index for each query. 23 on one table.
- `DISTINCT` hides a wrong join.
- Measured once, with warm memory.
- Hints for the planner, where statistics were old.

## Files

| Open | When |
|---|---|
| [references/plans.md](references/plans.md) | Reading plans, finding the expensive ones |
| [references/rewrites.md](references/rewrites.md) | Patterns that slow down, and indexes |
| [references/failures.md](references/failures.md) | Slow overnight, index ignored, sometimes slow |
| [references/example.md](references/example.md) | An order list with 9 seconds |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
