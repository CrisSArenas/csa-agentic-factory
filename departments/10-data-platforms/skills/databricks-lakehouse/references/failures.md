# Lakehouse failures: sign, cause, proof, repair

Everything here only reads, unless it says **changes**. Replace `cat.sch.tab`.

## Ingestion

### The stream stops with `UnknownFieldException`

- **This is a trap.** It is not broken. A new column arrived, and Auto Loader has already saved the new schema.
- **Prove:** the message names the new field. The next run goes on.
- **Repair:** let the job retry. Only if it stops **every** time, look for a schema that somebody fixed by hand, or a source that sends a different set of fields in each file.

### Values are missing, and no run failed

- **Cause:** a type that does not fit, a field with another upper or lower case, or a new field in `rescue` mode. All of them go into `_rescued_data`.
- **Prove:**

```sql
SELECT date(ingested_at) AS day, count(*) AS rows, count(_rescued_data) AS rescued
FROM cat.sch.bronze_orders GROUP BY 1 ORDER BY 1 DESC;
```

- **Repair:** add the field or type in silver, and load the affected days again. Then put an alert on "rescued above zero".

### A file was corrected at the source, but the table did not change

- **Cause:** Auto Loader remembers each file name and reads it once. The same name again is not a new file.
- **Repair:** the source sends corrections under a new name. For one old case, load that file by hand with a merge on the key.

### Everything is loaded again from the beginning

- **Cause:** the checkpoint is gone: deleted, moved, cleaned by a storage rule, or the code points to a new path.
- **Prove:** the version history shows a huge write after the change. `cloud_files_state('path')` on the checkpoint is empty or new.
- **Repair:** stop the stream first. Remove the duplicates by key, or go back with `RESTORE` (**changes**, ask first). Put checkpoints into a volume without a cleanup rule.

## Tables

### Many small files, slow reads

- **Prove:** in `DESCRIBE DETAIL`, `sizeInBytes / numFiles` is a few megabytes, and the table is more than some gigabytes.
- **Causes, most common first:** partitions on a column with many values, a stream that writes every few seconds, an external table that nobody cares for.
- **Repair:** move to clustering. For managed tables let predictive optimization work. Write less often.
- **Not a problem:** a table of 200 MB in 30 files. Leave it alone.

### Clustering is on, but nothing is faster

| Look at | If | Then |
|---|---|---|
| The filters of real queries | They do not use the key | Other keys, or `AUTO` |
| A function around the column, such as `date(ts) = ...` | The filter may not be able to skip files | Filter the plain column with a range |
| The history | No `OPTIMIZE` since the key was set | Old data is not clustered yet: `OPTIMIZE cat.sch.tab FULL` (**changes**, can take hours) |
| Position of the key in a wide table | After column 32 | Collect statistics for that column |

### `DELTA_CLUSTERING_COLUMNS_MISMATCH`

An overwrite names other clustering keys than the table has. Change the keys with `ALTER TABLE`, and leave them out of the write.

### `DELTA_CONCURRENT_APPEND` or `DELTA_METADATA_CHANGED`

- **Cause:** two writers touched the same rows, or someone changed the schema while a job was writing.
- **Prove:** `DESCRIBE HISTORY` shows who committed in the same minute.
- **Repair:** one writer for each table. If two are really needed: no partitions and deletion vectors on, so that conflicts are checked by row and not by file. Schema changes get their own quiet time.

### `DELTA_MULTIPLE_SOURCE_ROW_MATCHING_TARGET_ROW_IN_MERGE`

- **Cause:** the new data has the same key twice.
- **Repair:** keep the newest row for each key **before** the merge. Do not "solve" it with a random `dropDuplicates`. Without an order, you keep any of them.

## Pipelines

### Gold shows an old customer name for old orders

- **Cause:** the join happens in a streaming table. A streaming table reads each row once, and does not join again when the dimension changes.
- **Repair:** make the joined table a materialized view. Or keep the old value on purpose, and say so in the column name: `customer_name_at_order`.

### A streaming read fails after an `UPDATE` or `DELETE` in the source

- **Message:** `DELTA_SOURCE_TABLE_IGNORE_CHANGES`, or a text that says a change was detected.
- **Cause:** a stream from a Delta table accepts only added rows.
- **Repair:** if the change must flow on, read the change data feed. If not, set `skipChangeCommits`. Write down that deletes are now **not** passed on. For deletion requests by law, that matters.

### `DELTA_FILE_NOT_FOUND_DETAILED`

The stream was off for longer than the source table keeps old files (7 days by default). It needs a full refresh or a backfill. To prevent it: an alert when a stream has not run for two days.

### The table is empty after "just a refresh"

- **Cause:** someone chose **Full refresh**. It empties the table, removes the checkpoints and reads the source again. What the source has deleted does not come back.
- **Repair:** load the gap from bronze or from a backup. Do not plan on `RESTORE`: we could not confirm that it works for tables that a pipeline owns. For a healthy pipeline that only ran with wrong code, look at **Rewind** (Beta) instead of a full refresh. It brings data and progress back together.
- **Prevent:** set the table property `pipelines.reset.allowed` to `false` on every table whose source forgets.

### Rows are dropped, and nobody can say which

- **Cause:** `ON VIOLATION DROP ROW` without a side table. Only the count is kept.
- **Repair:** read bronze again with the opposite rule, and write that result to a side table from now on.

## Checked

Checked on 2026-12-31 in the official docs: [clustering](https://docs.databricks.com/aws/en/tables/clustering), [automatic clustering](https://docs.databricks.com/aws/en/tables/automatic-liquid-clustering), [partitions](https://docs.databricks.com/aws/en/tables/partitions), [managed tables](https://docs.databricks.com/aws/en/tables/managed), [medallion](https://docs.databricks.com/aws/en/lakehouse/medallion), [catalog binding](https://docs.databricks.com/aws/en/catalogs/binding), [Auto Loader schemas](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema), [Auto Loader in production](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/production), [streaming tables](https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables), [full refresh](https://docs.databricks.com/aws/en/ldp/full-refresh-st), [expectations](https://docs.databricks.com/aws/en/ldp/expectations), [AUTO CDC](https://docs.databricks.com/aws/en/ldp/cdc), [pipeline mode](https://docs.databricks.com/aws/en/ldp/pipeline-mode), [streams from Delta](https://docs.databricks.com/aws/en/structured-streaming/delta-lake), [row-level concurrency](https://docs.databricks.com/aws/en/optimizations/isolation/row-level-concurrency), [error names](https://docs.databricks.com/aws/en/error-messages/error-classes).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
