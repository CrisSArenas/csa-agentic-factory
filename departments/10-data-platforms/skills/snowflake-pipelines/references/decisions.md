# Pipeline decisions on Snowflake

## Which way in?

| | `COPY INTO` | Snowpipe | Snowpipe Streaming |
|---|---|---|---|
| Source | Files | Files | Rows from your program, or from Kafka |
| Starts | When you run it | When the storage reports a file | Always |
| Typical delay | Your schedule | About a minute after the event | From about 5 seconds |
| Compute | Your warehouse | Snowflake | Snowflake |
| You pay | Warehouse time | A fixed rate for each GB, no fee per file | A rate for each uncompressed GB |
| Default for errors | Stop everything | Skip the file | See channel errors and the error table |
| Remembers loaded files | 64 days, in the **table** | 14 days, in the **pipe** | No files. Named Channels keep a position |

**What decides:**

- Text files cost by their uncompressed size in Snowpipe, binary files such as Parquet by their stored size. So Parquet is usually cheaper to load there.
- Aim for files of about 100 to 250 MB compressed, or larger. The number of files limits how much runs at the same time. Very large files (100 GB) are a bad idea, because one error can cost the whole file.
- Snowpipe does not promise the order of files. If order matters, sort by a time from the source, later.

## Elastic or Named Channels?

| Elastic | Named |
|---|---|
| Delivered at least once. A retry can create duplicates | Exactly once, if you can send again from the last confirmed position |
| No order | Order within a channel |
| Many senders, nothing to manage | One channel for each partition of the source |
| Logs, sensors, clicks | Changes from a database, payments, stock |

Choose Named whenever a duplicate is a wrong amount of money. For Elastic, send an id with each event, and remove duplicates in the next step.

The older "classic" way of streaming is still supported, but Snowflake has announced that it plans to retire it. Use the high-performance way for everything new, and look up the current dates for what you have.

## What to do with a bad row?

| Rule | `ON_ERROR` | Good for | Price |
|---|---|---|---|
| All or nothing | `ABORT_STATEMENT` (default of `COPY INTO`) | Accounts, closing of a month | One bad row stops the night |
| No half files | `SKIP_FILE` (default of pipes) | Files that belong together. Each failed file is reported | Slower, and you send the file again under a new name |
| Keep the good, collect the bad | `CONTINUE` with `error_logging = true` | Many independent events | Files show as partly loaded. Messages are sent only if **no** row loads. You must check the error table |

Two effects of `error_logging` that surprise people: it also works for `insert`, `update` and `merge`, so those stop failing on such errors. And the error table holds the source data, also of masked columns. Restrict who can read it.

Number limits such as `SKIP_FILE_10` are not supported together with error logging.

## Dynamic table, or stream and task?

| Take a dynamic table | Take stream and task |
|---|---|
| One `SELECT`, joins and groups | Several statements that belong together |
| A delay of one minute or more | Every 10 seconds, or at 6:00 exactly |
| You want a correct result without writing the logic of changes | Procedures, calls to the outside, own retry rules |
| Late changes in every source must count | You must change single rows by hand later |

Between the two: a dynamic table with `REFRESH USING` and one `MERGE` or `INSERT`. Old rows stay as they are, and only the logic you write is applied.

## Which stream?

| Type | Shows | Use |
|---|---|---|
| Standard | Net changes: inserts, updates, deletes | The target must follow every change |
| Append-only | Inserted rows only, also if they were deleted later | Raw tables. Faster, and you may empty the raw table after use |
| Insert-only | New rows in external tables and externally managed Iceberg | You have no other choice there |

"Net" means: a row inserted and deleted between two reads is never seen. If you need each step in between, the source must send each step as a row.

An update appears as two rows, `DELETE` and `INSERT`, both with `metadata$isupdate = true`. A `merge` must use only one of them.

## Scheduled, triggered, or both?

| | How | When |
|---|---|---|
| Triggered | `when system$stream_has_data('s')`, no `schedule` | Arrival cannot be predicted. Runs at most every 30 seconds by default, 10 at the least |
| Scheduled with a condition | `schedule` and `when` | Collect an hour of changes, and skip if there are none |
| Scheduled only | `schedule` | The time itself matters, such as an export at 6:00 |

If a run is still busy at the next planned time, that time is skipped. So regular skips mean that the work no longer fits the rhythm.

## Compute for tasks

| Serverless | Own warehouse |
|---|---|
| Short or few tasks, steady run times | Many tasks that fill a warehouse |
| The start time is important | The work may not fail on an interruption. Serverless does not retry a task that calls a procedure |
| Set a maximum size. The default limit is XX-Large | A size you know. At least 60 seconds are billed for each start |

A serverless task that is triggered needs `target_completion_interval`.

## Limits that should be set on the first day

```sql
alter task load_orders set                       -- changes
  user_task_timeout_ms = 1800000,                -- 30 minutes
  suspend_task_after_num_failures = 3;
```

- A task graph stops after 10 failed runs in a row by default. Lower it if each run is expensive.
- `task_auto_retry_attempts` is off by default. Switch it on only for steps that are safe to repeat.
- A stream must be read before the history of its table ends. Without reading, Snowflake extends it up to 14 days by default (`max_data_extension_time_in_days`).

## Checked

Checked on 2026-12-31: [Snowpipe](https://docs.snowflake.com/en/user-guide/data-load-snowpipe-intro), [manage Snowpipe](https://docs.snowflake.com/en/user-guide/data-load-snowpipe-manage), [Snowpipe costs](https://docs.snowflake.com/en/user-guide/data-load-snowpipe-billing), [troubleshooting](https://docs.snowflake.com/en/user-guide/data-load-snowpipe-ts), [loading data](https://docs.snowflake.com/en/user-guide/data-load-considerations-load), [file sizes](https://docs.snowflake.com/en/user-guide/data-load-considerations-prepare), [COPY INTO](https://docs.snowflake.com/en/sql-reference/sql/copy-into-table), [error tables](https://docs.snowflake.com/en/user-guide/data-load-error-tables), [streaming](https://docs.snowflake.com/en/user-guide/snowpipe-streaming/data-load-snowpipe-streaming-overview), [channel types](https://docs.snowflake.com/en/user-guide/snowpipe-streaming/snowpipe-streaming-choosing-channel-type), [classic streaming notice](https://docs.snowflake.com/en/user-guide/snowpipe-streaming/snowpipe-streaming-classic-deprecation), [streams](https://docs.snowflake.com/en/user-guide/streams-intro), [tasks](https://docs.snowflake.com/en/user-guide/tasks-intro), [triggered tasks](https://docs.snowflake.com/en/user-guide/tasks-triggered), [task graphs](https://docs.snowflake.com/en/user-guide/tasks-graphs), [MERGE](https://docs.snowflake.com/en/sql-reference/sql/merge), [dynamic tables](https://docs.snowflake.com/en/user-guide/dynamic-tables/decision-guide), [refresh problems](https://docs.snowflake.com/en/user-guide/dynamic-tables/troubleshoot-refreshes), [COPY_HISTORY](https://docs.snowflake.com/en/sql-reference/account-usage/copy_history).

Rates and limits change. Look again before you calculate with them.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
