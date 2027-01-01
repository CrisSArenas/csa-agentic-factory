# What goes wrong with Databricks cost

For each sign: the usual cause, how to prove it, and the repair. Every repair is a change and needs a yes.

## Clusters

### All-purpose compute is the largest line

- **Cause:** clusters stay on, or scheduled work runs on them.
- **Prove:** script 2. Look at the hours for each day. People work 8 hours. A cluster with 20 or more hours a day is either forgotten or does jobs.
- **Repair:** auto termination for the first kind. For the second, a real job.
- **Trap:** jobs on all-purpose compute have **no** `job_id` in the usage table. So the list of expensive jobs looks harmless while the money is here.

### Auto termination is set, but the cluster never stops

- **Cause:** something talks to it: a notebook with a stream, a tool that checks the connection, a dashboard.
- **Prove:** in script 2, the processor is almost at rest, and the hours are still high. Then look at the cluster's own event log and notebooks.
- **Repair:** move that small visitor to a serverless warehouse, or end it.

### The cluster is large, and the work is not faster

- **Cause:** one step cannot be shared, one key has most of the rows, or the driver does the work.
- **Prove:** the driver is busy, and the workers are at rest (`driver` is a column in `system.compute.node_timeline`).
- **Repair:** first repair the step, see `spark-tuning`. Until then, a smaller cluster does the same for less.

## Jobs

### A job costs more each week

- **Cause:** it reads everything each time, and everything grows.
- **Prove:** script 4 for three months: the cost of one run rises, and the number of runs does not.
- **Repair:** read only what changed.

### A job costs twice as much since one day

| Found in the run | Cause |
|---|---|
| Each run has two tries | It fails and is tried again. You pay for both. Repair the error |
| Twice as many runs | A second schedule, or a copy after a deploy |
| Same runs, more DBUs for each | New code, more data, or performance mode instead of standard |

### Development costs as much as production

- **Cause:** schedules in the test workspace, full data, and jobs of people who changed teams.
- **Prove:** script 1, by workspace.
- **Repair:** development targets pause schedules by default, see `databricks-jobs`. A small sample of the data is enough for most tests.

## Warehouses

### It is billed all night

- **Cause:** a dashboard or an alert asks every few minutes, or auto stop is off.
- **Prove:** script 3: billed hours without a query, and hours with only one or two. Then list the queries of that time by `client_application` and `query_source`.
- **Repair:** first change the rhythm of the visitor. Then the auto stop.

### One team pays for everybody

- **Cause:** a shared warehouse has one tag.
- **Repair:** share the cost by the time of the queries, or use `system.billing.attributed_cost` (Beta). That table does **not** contain the waiting time. Say who pays for it, or the sum will never fit.

## Serverless

### Serverless grew, and we have not changed anything

Several features use serverless in the background, and do not need your decision:

| `billing_origin_product` | What it is |
|---|---|
| `PREDICTIVE_OPTIMIZATION` | Care of managed tables |
| `SQL` with a pipeline id | Refresh of materialized views and streaming tables |
| `DATA_QUALITY_MONITORING`, `LAKEHOUSE_MONITORING` | Checks of tables |
| `FINE_GRAINED_ACCESS_CONTROL` | Row filters and masks that are read from dedicated clusters |
| `VECTOR_SEARCH` | Search indexes that are always on |

The last but one surprises people: reading a protected table from **dedicated** compute uses serverless as well. Use standard access mode where possible.

### Care of tables became expensive

- **Cause:** one table is completely rewritten many times a day, or people set new clustering keys again and again. Each time, everything is sorted again.
- **Prove:** script 5: one table, operation `CLUSTERING` or `COMPACTION`, most of the DBUs.
- **Repair:** write only the changed part. Choose the keys once.
- **Not a repair:** switching the care off. Then files become small, reads become slow, and old files are never deleted.

### A pipeline runs all day for a report at 8:00

- **Cause:** continuous mode.
- **Repair:** triggered, once an hour or once a day. Nothing else in the code changes.

## Mistakes in measuring

| Mistake | Effect | Better |
|---|---|---|
| `record_type = 'ORIGINAL'` as a filter | Corrected rows count with the wrong value | Add up **all** rows. Negative ones cancel the wrong ones |
| Prices joined without time | Rows are counted twice after a price change | Use `price_start_time` and `price_end_time` |
| Only `usage_quantity` is added up | DBUs, gigabytes and tokens are mixed | Group by `usage_unit`, or calculate in money |
| Yesterday is included | It looks like a saving | End two days ago |
| A cluster joined with its settings | Each change of the settings gives one more row | Take only the newest row of each cluster |
| The region is forgotten | Billing is global, cluster and job tables are **regional**. Names are missing for other regions | Run it once in each region |
| A holiday week | It looks like a saving | Same weekdays, same work |
| List price is called "the bill" | Finance has another number, and trust is gone | Write "list price" into the title |

## When the saving does not arrive

1. Was the change really made? Look at the settings table, with the date.
2. Did the work move to another product? All-purpose down and jobs up is normal. Look at the sum.
3. Did the amount of work grow? Compare the cost of **one run**, or of a million rows.
4. Is it in the cloud bill? Classic down means fewer machines there. Serverless up means more DBUs here.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
