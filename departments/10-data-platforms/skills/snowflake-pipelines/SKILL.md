---
name: snowflake-pipelines
description: "Builds and repairs data pipelines on Snowflake so that a second run never changes the result: COPY INTO, Snowpipe, Snowpipe Streaming, streams, tasks and dynamic tables. Use when files do not load, rows appear twice or are missing, a stream is stale, a task fails or is skipped, a dynamic table stops refreshing, a pipe must be changed or recreated, bad rows must be kept, or old data must be loaded again."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Snowflake pipelines

A pipeline is good when you can run it again without fear. Snowflake remembers which files it has loaded, but it does so in several places, for different times, and some commands erase that memory. Most duplicates and most gaps come from there, not from your SQL.

## When to use

- New loading from files, events, or a source database into Snowflake
- Rows are missing, doubled or late
- A pipe, stream, task or dynamic table has stopped, or must be changed
- Old data must be loaded again
- Not for the structure of tables. Use `snowflake-design`
- Not for the general method of a large reload on any platform. Use `backfill` together with this skill

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `show`, `describe`, `system$pipe_status`, `copy_history`, `validate`, all files in `scripts/` | `create or replace` on a pipe, stream or table: it erases the memory of what was done |
| `copy into ... validation_mode = return_errors`: it checks and loads nothing | `force = true`, `purge = true`, `alter pipe ... refresh` |
| `select` from a stream: it does not move the position | Any DML that reads a stream, also a test `insert`: it **uses up** the changes |
| A copy of the pipeline in a development schema | Resume, suspend or run tasks and pipes in production |

Before any change, note the time, and the last file or row that is correct.

## Steps

### 1. State the promise

Source, one row is what, key, how late is acceptable, and what happens with a bad row: stop, skip the file, or keep the row aside. Write down who gets the message when it fails. Without a name, nobody will.

### 2. Choose the way in

```
Files, large, on a schedule             -> COPY INTO from a task
Files, at any time, minutes are fine    -> Snowpipe with events
Rows or events, seconds matter          -> Snowpipe Streaming
   order and no duplicates needed       ->   Named Channels
   duplicates can be removed later      ->   Elastic Channels
A database or SaaS product as source    -> a connector, before you write code
```

### 3. Land it raw, with an address for each row

The raw table gets what the source sent, plus file name, row number in the file, and load time. No joins, no business rules. With these three columns you can find, count and delete one bad load. Without them you can only start again.

### 4. Make each step safe to repeat

Pick one pattern for each step, and write it in the code:

| Pattern | Safe to repeat because |
|---|---|
| `merge` on the key, from a source with **one row per key** | The second run finds equal rows |
| Delete one day and insert it again, in one transaction | The day is replaced, not added |
| Dynamic table | Snowflake calculates the result from the source |
| Plain `insert` | It is **not**. Only for raw tables |

A `merge` is not safe by itself. If two source rows fit one target row, it fails, or with one setting changed it picks any of them.

### 5. Choose how it moves on

Use a dynamic table when the step is one `SELECT`. Use a stream with a task when it needs several statements or a procedure. Give every consumer its own stream. In a task with several statements on one stream, put them into one transaction, so that all see the same changes.

### 6. Decide about errors before the first error

- `COPY INTO` stops at the first error by default. A pipe skips the whole file by default. Know which one you have.
- To keep bad rows, switch on `error_logging` for the table and load with `on_error = continue`. Then the load is "successful" with rows missing. So a check of the error table is part of the job, not an extra.
- Set `suspend_task_after_num_failures`, a timeout, and an alert. Dynamic tables need their own alert.

### 7. Test the bad days

In development: run the same load twice. Send a file with a broken row. Send a corrected file with the **same name**. Stop the task for a day. Send yesterday's data late. Compare counts and sums each time.

### 8. Watch it

Run these once a day, or make alerts from them:

- `scripts/1_loads.sql`: files that failed, loaded in part, or loaded more than once
- `scripts/2_tasks.sql`: failures, skipped runs, and tasks that are slower than before
- `scripts/3_streams.sql`: streams that will soon be stale
- `scripts/4_dynamic_tables.sql`: failures, late tables, and complete rebuilds

The views are late, from 45 minutes to 3 hours. For the last hour use the table functions in `information_schema`.

### 9. Change a pipe in the right order

Pause, wait until the queue is empty, save the definition, replace, resume, then refresh **only** for files after the pause. The full order is in [failures](references/failures.md). Skipping the time limit in the last step loads a week of files again.

## Done when

- The same input twice gives the same counts and sums, and you have both numbers
- A broken row is found in the place you planned, and a person got the message
- Rows in the source, in raw, in the error table and in the result add up
- You can name the command that reloads one day

## Common mistakes

- Looking into a stream with `create table test as select * from my_stream`. The changes are now gone for the real consumer.
- Sending a corrected file with the same name. The pipe ignores it.
- Loading old files with `COPY INTO` next to a pipe. Each keeps its own memory, so files arrive twice.
- One stream for two tasks. Each gets a part.
- A task each minute for data that arrives twice a day. Let the stream trigger it.
- Believing "succeeded". A load with `continue` succeeds with half of the rows.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You must choose a way to load, an error rule, a stream type, or the compute for a task |
| [references/failures.md](references/failures.md) | Something is missing, doubled, stale or stopped. Also: replace a pipe safely, reload old data |
| [references/example.md](references/example.md) | You want to see an incident with duplicates from start to end |
| `scripts/*.sql` | Daily check. Read-only. They need a Snowflake account |

Not connected to or approved by Snowflake.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
