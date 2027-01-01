# Pipeline failures: sign, cause, proof, repair

Queries only read, unless it says **changes**. `DB`, `SCH` and names must be replaced.

## A. Files do not arrive

Ask the pipe first:

```sql
select system$pipe_status('DB.SCH.ORDERS_PIPE');
```

| You see | Cause | Do |
|---|---|---|
| `PAUSED` | Somebody paused the pipe, its schema or the account | `show parameters like 'PIPE_EXECUTION_PAUSED' in pipe ...` shows the level. Resume there |
| Paused for more than 14 days | The pipe is stale. Files waiting longer are dropped | `system$pipe_force_resume` with the staleness option (**changes**), then load the gap with part D |
| `STOPPED_STAGE_ALTERED` | The address of the stage was changed | The pipe must be replaced, part C |
| `RUNNING`, and `lastReceivedMessageTimestamp` is old or missing | Events of the storage do not reach Snowflake | Check the event rule of the bucket, its prefix and the queue |
| Received, but not forwarded | The file is outside the path of the pipe | Compare stage URL + path with the real file name |
| `RUNNING`, queue grows, oldest file stays the same | It is stuck on one file | Snowflake Support, with the name of the file |
| All is fine, the file is still missing | It failed, or was ignored as known | Part B |

## B. A file arrived, but not its rows

```sql
select file_name, status, row_count, error_count, first_error_message, last_load_time
from table(DB.information_schema.copy_history(
  table_name => 'SCH.ORDERS', start_time => dateadd(hour, -24, current_timestamp())))
order by last_load_time desc;
```

| Status | Meaning |
|---|---|
| `Load failed` | With the default of a pipe, one bad row is enough to skip the file |
| `Partially loaded` | `on_error = continue`. The rest is only in the error table, and only if it was switched on before |
| One old line for a file you sent again | The pipe knows this name from the last 14 days and ignores it, **also if the content is new and the first try failed** |

**Repair:** send the corrected file with a new name. Or load it once with `copy into ... files = ('...')` (**changes**), after you checked that none of its rows are there.

## C. Replace a pipe without losing or doubling files

`create or replace pipe` empties its memory. This order keeps you safe. Steps 1, 4, 5, 6 and 7 **change** things.

1. Pause the pipe, and save the time in UTC.
2. Wait until `pendingFileCount` is 0, or the oldest waiting file is newer than that time.
3. Save `get_ddl('PIPE', ...)`, the grants, and the list of failed files. The table function forgets them after step 4.
4. Replace it. Keep `auto_ingest`.
5. Pause the new one, and set grants again.
6. Resume, and check `RUNNING`.
7. `alter pipe ... refresh modified_after = 'the saved time'`. It reaches back at most 7 days.
8. Files from the last minutes before the pause can fall through. Compare `list @stage/path` with the view `copy_history` a few hours later.

**Without `modified_after` in step 7, up to 7 days of files are loaded a second time.**

## D. Load old files again

| Files from | Use |
|---|---|
| The last 7 days, never loaded | `alter pipe ... refresh` with `prefix` and `modified_after` |
| Older | `copy into` with a list of `files` or a `pattern` |
| Older than 64 days | The same, with `load_uncertain_files = true`. Without it, they are skipped without an error |

`copy into` does not know what the pipe has loaded. So first delete the day in the target, or list only the missing files. `force = true` loads everything again and is almost never the answer. For more than a few days, work in parts and use the skill `backfill`.

## E. Rows are there twice

| Cause | Prove it |
|---|---|
| The pipe was replaced and refreshed without a time | The same `file_name` with two load times, `scripts/1_loads.sql` |
| `copy into` and a pipe for the same folder | The same file, once with a pipe name, once without |
| A cloned database, whose pipe names the production table | Two pipes with the same target |
| The source sends again after a timeout | Different files, same keys |
| Elastic Channels retry | The same event id, seconds apart |
| A plain `insert` task was run again | Same rows, load times of two task runs |

**Repair:** delete by file name and load time, never with `select distinct` on everything. Real equal rows exist. Count before, and compare after.

## F. Streams

### Stale

- **Sign:** an error on reading, or `stale = true` in `show streams`.
- **Cause:** nobody read it until the history of the table ended. Or the table was created again with `create or replace`, which ends the history at once.
- **Repair, changes:** create the stream again. Then the gap must be closed: compare source and target by key for the time without a stream. A new stream starts now, and does not show the past.
- **Prevent:** an alert from `scripts/3_streams.sql`. For a table with `create or replace` in its job, change the job.

### Empty, although the table changed

| Cause | Check |
|---|---|
| Another task or a curious person used the changes in a DML | Query history for the stream name, with `insert`, `merge` or `create table` |
| Append-only stream, and only updates arrived | `show streams`: mode |
| The transaction began before the change | The stream shows the state at the beginning of the transaction |

### The merge fails: several source rows for one target row

- **Cause:** the same key changed twice since the last run, in an append-only stream. Or the source has duplicates.
- **Repair:** keep the newest row per key before the merge. In a standard stream also leave out the old half of each update:

```sql
merge into cleaned.orders t
using (
    select order_id, status, amount, updated_at, metadata$action as action
    from raw.orders_stream
    where not (metadata$action = 'DELETE' and metadata$isupdate)
    qualify row_number() over (partition by order_id order by updated_at desc, metadata$action desc) = 1
) s
on t.order_id = s.order_id
when matched and s.action = 'DELETE' then delete
when matched and s.updated_at >= t.updated_at then
    update set status = s.status, amount = s.amount, updated_at = s.updated_at
when not matched and s.action = 'INSERT' then
    insert (order_id, status, amount, updated_at)
    values (s.order_id, s.status, s.amount, s.updated_at);
```

- **Trap:** setting `error_on_nondeterministic_merge = false`. The error is gone, and any of the rows wins.

## G. Tasks

| Sign | Cause | Do |
|---|---|---|
| Created, and never ran | New tasks are suspended | Resume the children first, then the root |
| Stopped last night | Limit of failures in a row | Repair the cause, then resume |
| State `SKIPPED` often | The run before was not finished, or the condition was false | Compare run time with the rhythm |
| Runs, but fails with a right that you have | It runs with the role that **owns** it, not with yours | Test with that role |
| A change has no effect | A running graph keeps its old version | Suspend the root, change, resume |
| Fails on `autocommit` | Tasks need `autocommit = true` | Write `begin ... commit` inside a procedure |

After a repair, `execute task ... retry last` (**changes**) continues from the failed step, and does not repeat the good ones.

## H. Dynamic tables

See "Dynamic tables" in the failures page of `snowflake-design`. For a fast answer run `scripts/4_dynamic_tables.sql`. Always repair the highest failing table in the chain. The ones below recover alone, except those that were suspended by hand.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
