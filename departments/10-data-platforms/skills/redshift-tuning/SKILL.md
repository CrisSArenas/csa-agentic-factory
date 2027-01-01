---
name: redshift-tuning
description: "Finds why Amazon Redshift is slow or expensive and repairs it in the right order: waiting, locks, plans, distribution and sort keys, statistics, vacuum, workload management, Spectrum and Serverless capacity. Use when a Redshift query or dashboard is slow, queries queue, a cluster is full or someone wants to resize it, a plan shows DS_BCAST_INNER or DS_DIST_BOTH, a table has skew, or the question is provisioned or serverless."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Redshift tuning

On Redshift, a slow query usually waits or moves data. It waits in a queue, for a lock, or for the one slice that got most of the rows. Or it sends a whole table across the network because two tables are not stored together. More hardware helps against the first kind only sometimes, and against the last kind hardly at all. So find out which one you have.

## When to use

- Queries, dashboards or loads on Redshift are slow, or became slow
- Someone wants a larger cluster, more RPUs, or a move to Serverless
- New large tables need distribution and sort keys
- The bill for Serverless, Spectrum or concurrency scaling is a surprise
- Not for SQL tuning that has nothing to do with Redshift. Use `sql-tuning`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `explain`, `scripts/*.sql`, the console | `alter table ... alter distkey`, `alter sortkey`: they move the data of the whole table |
| Tests on a copy in a test schema, outside busy hours | `vacuum` and `analyze` in busy hours. They use much disk traffic |
| | Resize, pause, other node types, changes of RPU. Running queries can be dropped |
| | Changes of workload management. Some restart the database |
| | `cancel`, `pg_terminate_backend`, and any limit that stops user queries |

`explain` does not run the query. `explain` with the real run numbers does not exist here: read `scripts/4_one_query.sql` after the run.

## Steps

### 1. Ask what "slow" means

Which query, since when, how slow before, at what time of day, and who waits? Write one number that must get better. Check if it is a provisioned cluster or Serverless, because tools and repairs differ.

### 2. See where the time goes

Run `scripts/1_where_time_goes.sql`. It splits the time of all queries by hour:

| Largest part | Go to |
|---|---|
| Queue | Workload, step 7 |
| Lock | [failures](references/failures.md), "Locks". No key will help |
| Planning and compiling | Many different query texts, or the first run after a change. Measure the second run |
| Execution | Step 3 |

### 3. Find the expensive work

Run `scripts/2_expensive_queries.sql`. It puts queries together that differ only in their values. A query of 2 seconds that runs 40,000 times a day is a bigger problem than one of 10 minutes. Ask first if somebody needs it, and that often.

### 4. Read one query completely

Take the worst one. Look at `explain` for how the tables are joined, and at `scripts/4_one_query.sql` for what really happened.

| You see | It means |
|---|---|
| `DS_DIST_NONE`, `DS_DIST_ALL_NONE` | Good. The rows are already together |
| `DS_BCAST_INNER` with a large table, `DS_DIST_BOTH` | Data travels. Look at the distribution keys |
| `DS_DIST_ALL_INNER` | Everything goes to one slice. The outer table is `ALL` by mistake |
| Nested loop | A join condition is missing |
| High `data_skewness` or `time_skewness` | One slice works, and the others wait |
| Blocks spilled to disk | Too little memory for this query, or too many rows too early |
| `is_rrscan` is false on a big table | The sort key does not help this filter |

### 5. Check the tables in it

Run `scripts/3_tables.sql`: size, keys, skew, unsorted part, age of statistics. Old statistics first, because `analyze` is cheap and can change the plan alone.

### 6. Choose keys, or let Redshift choose

New tables: `DISTSTYLE AUTO` and `SORTKEY AUTO`, unless you can prove something better. Look at `scripts/5_recommendations.sql` before you think for yourself. Set keys by hand for the one or two joins that carry the business, and know that automation then leaves that table alone. See [decisions](references/decisions.md).

Test on a copy with real data. Compare the second run, not the first.

### 7. Order the workload

Provisioned: automatic workload management, a few queues by role or group, priorities, and rules that stop runaway queries. Short query acceleration stays on. Concurrency scaling for the queue where people wait, with a usage limit. Serverless: limits, roles and queues exist, but no priorities.

Loads and dashboards that hurt each other for months belong on separate compute with data sharing.

### 8. Only now: change the size

It is the right answer when the queue is long although queries are healthy, or when many healthy queries spill. Before that, calculate what it does to your worst query. A query that waits for one overloaded slice gets almost nothing from twice the nodes.

### 9. Prove it

Same query, same data, three runs without the result cache (`set enable_result_cache_for_session to off;`). Then one normal week: the number from step 1, queue time, and cost. Keep the way back until then.

## Done when

- The cause is one sentence, with the line from the plan or view that proves it
- The number from step 1 is better in a normal week, not only in a test
- No other important query became slower. You checked the top ten
- Limits exist for runaway queries, and for everything that is billed by use
- Each key set by hand has a written reason

## Common mistakes

- Resizing first. It is expensive, and the skew comes along.
- The date as distribution key. Everybody asks for yesterday, and yesterday lives on a few slices.
- `ALL` for a table that is loaded every hour.
- Measuring the first run, with compile time, or the third, from the result cache.
- Trusting primary keys. They are not enforced, and the planner believes them. Wrong keys can give wrong results.
- A nightly `vacuum` of everything, because it was needed ten years ago.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You must choose provisioned or Serverless, keys, queues, or where data lives |
| [references/failures.md](references/failures.md) | You see a sign and want cause, proof and repair |
| [references/example.md](references/example.md) | You want to see why a bigger cluster was not bought |
| `scripts/*.sql` | You need numbers. Read-only. They need a Redshift connection |

Not connected to or approved by Amazon Web Services.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
