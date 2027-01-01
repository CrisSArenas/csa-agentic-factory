# BigQuery design failures: sign, cause, proof, repair

The commands here only read, unless it says **changes**.

## A. A query reads too much

| Sign | Cause | Proof | Repair |
|---|---|---|---|
| The dry run shows the whole table, although there is a date filter | The filter is not constant: a subquery, another column, or math on the partition column | Replace the value with a fixed date, and run the dry run again. It drops | Read the value into a variable first. Keep the partition column alone on one side |
| A filter with `EXTRACT(MONTH FROM ts)` or `FORMAT_DATE` prunes nothing | Only some functions are supported, such as `DATE()`, `TIMESTAMP_TRUNC` or `EXTRACT(YEAR ...)` | Dry run with `ts >= ... AND ts < ...` | Write the range |
| The filter is on a cluster column, and it still reads all | It is the second or third column, without the first | Look at `clustering_ordinal_position` in `INFORMATION_SCHEMA.COLUMNS` | Add the first column to the filter, or change the order |
| Clustering helps new data only | It was added later with `ALTER` or `bq update` | Compare billed bytes for a new and an old date | Rewrite the old partitions (**changes**, and costs a full read) |
| A table with a date filter reads everything since change data capture began | The merge at query time switches pruning off | `max_staleness` is not set | Set it to the delay the readers accept |
| The row policy filters by region, and bytes do not drop | Policies never take part in pruning | Compare with the same filter in the query | Add the filter to the query too |

**Trap:** the dry run is high, and the bill is low. This is normal for clustered tables. Judge clustering by billed bytes only. `maximum_bytes_billed` compares the estimate too, so it can stop a cheap query.

## B. Error messages

**`Cannot query over table '...' without a filter that can be used for partition elimination`**
The guard works. Someone has no filter on the partition column, or only one combined with `OR`. Repair the query. Do not remove the guard.

**`Too many partitions produced by query, allowed 4000, query produces at least N partitions`**
One job may change 4,000 partitions. Load the history in several jobs, for example one for each year.

**`Quota exceeded: Your table exceeded quota for Number of partition modifications to a column partitioned table`**
Many small load or query jobs write to many partitions. The limit cannot be raised. Put files together in one job, use larger partitions, or stream. DML statements and streaming do not count here.

**`Too many DML statements outstanding against table ..., limit is 20`**
Somebody uses BigQuery like an application database: one `UPDATE` for each event. Two changing statements run at a time, and 20 wait. Collect changes in a staging table, and run one `MERGE`.

**`Exceeded rate limits: too many table update operations for this table`**
A loop changes the table every second. Find the job in `INFORMATION_SCHEMA.JOBS` by `destination_table`, and batch it.

**`billingTierLimitExceeded`**
The query computes a lot over little data, and on-demand does not allow that. Typical cause: a join that multiplies rows. Check the join keys before you ask for slots.

**`Not found: Table ... was not found in location US`**
Usually not a missing table. The job runs in another location than the dataset. Set the location of the job.

## C. The numbers are wrong

### Duplicates after streaming

- **Cause:** the default stream delivers at least once. Or a retry in the client sends the batch again.
- **Prove:** `select event_id, count(*) ... group by event_id having count(*) > 1` for one day.
- **Repair:** choose one. A stream with offsets for exactly once, a daily job that rewrites yesterday without duplicates, or a view that keeps the latest row.
- **Trap:** a primary key in the table definition does not remove duplicates. It makes them worse, because the optimizer trusts it.

### Rows of the last minutes are missing

- **Cause:** new streamed rows wait in `__UNPARTITIONED__`. In tables partitioned by ingestion time, a filter on `_PARTITIONTIME` leaves them out.
- **Prove:** count the rows with `_PARTITIONTIME IS NULL`.
- **Repair:** add `OR _PARTITIONTIME IS NULL`, or partition by a real column.

### A day has too many rows, and the next one too few

- **Cause:** partition borders are UTC, and the report uses local time.
- **Prove:** the difference is equal to the rows of one or two hours around midnight.
- **Repair:** a business date column, calculated once while loading.

### Sums differ after a join

- **Cause:** two arrays were unnested in one query, so each child of one is joined to each child of the other.
- **Prove:** the count is the product of both counts.
- **Repair:** aggregate each array in its own subquery.

## D. Streaming and changes do not fit together

| Sign | Cause | Repair |
|---|---|---|
| `UPDATE` or `DELETE` fails on rows that were just written | They came through the older REST method. Rows of the last 30 minutes cannot be changed | Wait, or write with the gRPC method. There it works, but not inside a transaction |
| `SCHEMA_MISMATCH_EXTRA_FIELD` | The sender has a new field, and the table does not | Add the column first. Then open new connections, after some minutes |
| `OFFSET_OUT_OF_RANGE` | An earlier write in this stream failed | Go back to the last row that was confirmed |
| Parallel `MERGE` jobs fail from time to time | They change the same partition | One job for each partition, or one after the other. Do not wrap a single statement in a transaction: this locks the whole table |

## E. Something disappeared

| Sign | Cause | What to do now |
|---|---|---|
| Old partitions are gone | `partition_expiration_days`, perhaps taken from the dataset default | Restore the **whole** table from a time before. You cannot restore one partition. The restored table also gets the expiration, so change it first |
| A table was replaced by mistake | `CREATE OR REPLACE` or a load with truncate | Query `FOR SYSTEM_TIME AS OF` inside the time travel window: 7 days by default, 2 at least |
| It is older than the window | It is in fail-safe for 7 more days | Call Google support at once. The copy must end before the 7 days are over |
| Suddenly everybody sees all rows | The last row policy is gone, usually after a replace | Take the access to the table away first. Then repair. See [security](security.md) |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
