---
name: postgres-tuning
description: "Makes slow PostgreSQL queries fast by reading the real plan, choosing the right index and repairing wrong row estimates. Use when a Postgres query, API or report is slow, when EXPLAIN shows a Seq Scan, a wrong row count or a sort on disk, when the processor is at 100%, or when someone asks which index to create or which setting to change."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# PostgreSQL tuning

Almost every slow Postgres query has one of three causes: it reads far more than it returns, the planner guessed the number of rows wrong, or it is not slow at all and waits for a lock. The plan tells you which one. So no index and no setting before you have read the plan.

## When to use

- One query, page or report is slow, or the whole server is busy
- A query was fast last week and is slow today
- Someone wants a new index, or suspects that there are too many
- Not for locks, connections, vacuum and replication. Use `postgres-operations`
- Not for other databases. The method for all engines is in `sql-tuning`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `EXPLAIN` without `ANALYZE`, and the scripts 1 to 4 | `EXPLAIN ANALYZE` in production. It **runs** the query |
| `EXPLAIN ANALYZE` of a `SELECT` on a copy | `CREATE INDEX`, `DROP INDEX`, `ANALYZE` on huge tables, any setting |
| | Script 5 on a large table. It reads much of it |

`EXPLAIN ANALYZE` of an `UPDATE`, `DELETE` or `INSERT` really changes the data. Put it between `BEGIN` and `ROLLBACK`, on a copy.

## Steps

### 1. Find the query that matters

Run `scripts/1_top_queries.sql`. It sorts by **total** time. A query of 4 ms that runs 2 million times an hour matters more than a report of 30 seconds once a day.

Is there no `pg_stat_statements`? Then ask the owner to switch it on. Without it you tune what people complain about, and not what costs.

### 2. Get the real plan, with real values

```sql
explain (analyze, buffers, settings) select ...;
```

- Use values of a **slow** case. The plan for a small customer says nothing about the largest one.
- `settings` shows which options differ from the default. Old emergency settings hide there.
- From version 18 on, `buffers` is included by itself.
- Does the app use prepared statements? After five runs, Postgres may switch to one general plan for all values. Test that one with `explain (generic_plan)`.

### 3. Read it in this order

1. **Actual against estimated rows.** Start at the deepest line. Find the first place where they differ more than ten times. Everything above it is built on a wrong number. Repair this first.
2. **Rows removed by filter.** Large means: it reads much and throws it away. This is where an index helps.
3. **Loops.** Time and rows are for **one** loop. 0.05 ms with 200,000 loops is 10 seconds.
4. **Buffers.** `read` came from outside the cache, and `hit` from memory. Blocks are 8 kB. 1,000,000 blocks are 7.6 GB, even if they are all hits.
5. **Disk.** `external merge Disk` or `Batches` above 1 mean that the memory was not enough.

If planning and execution together are fast and the app is still slow, the time is lost somewhere else: locks, network, or 500 small queries for one page.

### 4. Choose the smallest repair

```
estimate wrong?                 -> ANALYZE, more statistics, extended statistics
reads much, returns little?     -> an index, or a better one
condition hides the column?     -> rewrite the condition
many loops of a small query?    -> one query for all
too much returned?              -> fewer rows and columns, a limit
memory too small for a sort?    -> less to sort, then work_mem for this query
everything right, still slow?   -> calculate it before, or store it differently
```

Details are in [decisions](references/decisions.md). The signs are in [failures](references/failures.md).

### 5. Test one change

On a copy with real size. Run it three times, and compare the same value **and** two other values. Look at the blocks and not only at the time. The time changes with the cache, and the blocks do not.

Is the result the same? Compare with the check in `sql-tuning`.

### 6. Bring it in without blocking

```sql
set lock_timeout = '3s';
create index concurrently orders_customer_open_idx on orders (customer_id, created_at) where status = 'open';
```

`CONCURRENTLY` lets others write. It takes longer, cannot run inside a transaction, and leaves an **invalid** index behind when it fails. Look with script 3, part A, and remove the broken one. Creating it is a change that needs a yes.

### 7. Prove it in production

The same row in script 1, one day later: mean time, blocks per call, calls. And look at writes: each index makes every insert more expensive.

## Done when

- You can name the line of the plan that cost the time, and why
- Before and after are measured with real values, in time and blocks
- The result of the query did not change
- No invalid and no useless index is left

## Common mistakes

- Creating the index that a tool suggests without asking if a similar one exists.
- Testing on 1,000 rows. There, a Seq Scan is right.
- Switching off `enable_seqscan` in production. It is a tool for questions and not a repair.
- Raising `work_mem` for the whole server. Each sort of each query of each connection may use it.
- Comparing the first run with the second. The second found everything in memory.
- Believing that a Seq Scan is bad. For a large part of a table, it is the best way.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | You see something in the plan, and want the cause and the repair |
| [references/decisions.md](references/decisions.md) | You choose an index, statistics, a setting or partitions |
| [references/example.md](references/example.md) | You want to see a plan read from start to end |
| `scripts/1_top_queries.sql` to `5_bloat_of_one_table.sql` | You need numbers. They only read |

Not connected to or approved by the PostgreSQL project.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
