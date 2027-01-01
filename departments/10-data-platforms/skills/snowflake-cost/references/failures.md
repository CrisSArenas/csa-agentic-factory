# What goes wrong with Snowflake cost

Each part has the sign, the usual cause, how to prove it and the repair. Prove it before you repair it.

## Warehouses

### It runs all day, but few queries run

- **Cause:** auto-suspend is long or off, or something small wakes it every few minutes: a monitoring tool, a dashboard that refreshes itself, a task.
- **Prove:** script 2 shows a high idle share. Then list the queries of that warehouse by hour and user. Look for the same tiny query at a fixed rhythm.
- **Repair:** shorter suspend. Move the small visitor to a warehouse that is already awake, or let it ask less often.

### The bill went up, and nobody changed the SQL

- **Cause:** more rows, a new user or tool, a larger size that was "temporary", or more clusters.
- **Prove:** compare credits by warehouse for each day. Find the day. Then look for `ALTER WAREHOUSE` in the query history of that day.
- **Repair:** go back to the old size if the reason is gone. If the data grew, continue with "reads the whole table".

### Larger did not help

- **Cause:** the time is not spent on computing. It waits for a lock, a queue or one single large step that cannot be shared.
- **Prove:** in the query profile, look at the time for each step. In the history, compare `execution_time` with the queued times.
- **Repair:** go back to the smaller size. Repair the step.

### Smaller made it more expensive

- **Cause:** it began to spill to remote storage.
- **Prove:** `bytes_spilled_to_remote_storage` is above zero after the change and was zero before.
- **Repair:** go back. Then reduce the work: fewer columns, filters earlier, smaller parts.

## Queries

### One small query costs more than all the large ones

- **Cause:** it runs all the time. Usually from a tool with automatic refresh, or a loop in code that asks once for each row.
- **Prove:** script 3 shows many runs with a low cost for each one.
- **Repair:** one query for all rows, a slower refresh, or a small prepared table.

### It reads the whole table for one day of data

- **Cause:** Snowflake skips blocks only when it can see the limits of the filter column. A function around the column, a different type, or data in random order prevents it.
- **Prove:** script 5: `partitions_scanned` is close to `partitions_total`, although the filter is narrow.
- **Repair, in this order:** filter on the plain column. Load the data in the order of that column. Only then think about a clustering key, because it has its own running cost.

### The same question is paid for again and again

- **Cause:** the result cache is not used. It needs exactly the same text, unchanged data, and no functions such as a random number. It lasts 24 hours after the last use.
- **Prove:** the same query hash several times, with bytes scanned each time.
- **Repair:** let the tool send the same text. Remove comments with a changing time from the query.

## Serverless

Resource monitors do not stop any of this.

| Large line | Usual cause | First question |
|---|---|---|
| Automatic clustering | A key with too many different values, or a table that changes all the time | Did the key make any important query cheaper? If not, suspend it |
| Search optimization | Switched on for whole tables | Which queries look up single values? Keep only these columns |
| Materialized views | The base table changes very often | Is it read more often than it is rebuilt? |
| Pipes | Thousands of tiny files | Can the source send fewer and larger files? |
| Serverless tasks | Runs every minute without new data | Add a condition: only when the stream has data |
| Replication | Everything is copied, also temporary data | What is really needed after a disaster? |

## AI services

- **Sign:** an AI line that grows from week to week.
- **Cause:** a function over a whole table that runs again for old rows, or a large model for a simple job.
- **Prove:** the usage views for AI features in `ACCOUNT_USAGE` show it by query and model. Read the current list in the [AI pricing page](https://docs.snowflake.com/en/user-guide/snowflake-cortex/pricing), because names and prices change.
- **Repair:** only new rows, save the answers, the smallest model that passes your test, and a budget with a message.

## Storage

### Old versions are larger than the table

- **Cause:** it is completely rewritten often, with long Time Travel and fail-safe.
- **Prove:** script 6: time travel bytes plus fail-safe bytes above active bytes.
- **Repair:** change only the rows that changed. Or make it transient, if it can be rebuilt and the owner agrees.

### A deleted table still costs money

- **Cause:** a clone still uses its blocks.
- **Prove:** `retained_for_clone_bytes` above zero.
- **Repair:** find the clones with the same `clone_group_id`, and ask if they are needed.

## Mistakes in measuring

| Mistake | Effect | Better |
|---|---|---|
| Today is included | The views are late: 45 minutes for the query history, up to 8 hours for the cost of each query | End with yesterday |
| Adding up the cost of queries and calling it the bill | Idle time, serverless and very short queries are missing | Start from the metering views |
| Comparing a holiday week | It looks like a saving | Same weekdays, same work |
| Times in the local zone | Days do not match the bill | Set the session to UTC |
| Adaptive warehouses in the idle query | The value is empty, and it looks like 100% idle | The script leaves them out. Use `QUERY_METERING_HISTORY` |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
