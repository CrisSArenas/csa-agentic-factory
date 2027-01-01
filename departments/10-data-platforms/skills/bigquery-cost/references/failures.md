# What goes wrong with BigQuery cost

Prove the cause before you repair it. Everything here only reads, unless it says **changes**.

## A. My numbers do not match the bill

| Cause | How you see it | What to do |
|---|---|---|
| Scripts are counted twice | `statement_type = 'SCRIPT'` holds the sum of its children | Leave these rows out, as the scripts here do |
| A filter `statement_type != 'SCRIPT'` also drops rows where the value is empty | Load and background jobs are missing | Add `or statement_type is null` |
| Row policies hide the bytes | `total_bytes_billed` is empty, without an error | Count these queries, and say that their cost is unknown |
| Days do not match | The bill uses Pacific Time, and the views UTC | Compare whole weeks or months |
| Training a built-in model costs 50 times the normal rate | The bill is higher than bytes x price | Look for `CREATE_MODEL` |
| Jobs ran in another region or project | One view shows one region | Repeat for each region. Use the view for the organization |
| Slots: you added up what jobs used | You pay for what was switched on, also if a job failed | Use `RESERVATIONS_TIMELINE`, as script 3 does |
| The job is older than 180 days | The views end there | Export them on a schedule, if you need more |

Queries with an error cost nothing. A query that **you** cancel can cost up to its full price.

## B. On-demand

### A small query costs the most

- **Cause:** a dashboard or program runs it every few minutes, for the whole table.
- **Prove:** script 2: many runs, few GiB for each.
- **Repair, in this order:** a constant filter on the partition column, a slower rhythm, a materialized view.

### The cache never helps

- **Cause:** the text changes each time (even a comment), it contains `CURRENT_DATE()` or `CURRENT_TIMESTAMP()`, new rows are streamed into the table, a target table is set, or the table has row policies.
- **Prove:** `cache_hit` is false for equal texts.
- **Repair:** let the program send the date as a fixed value. Do not build a plan on the cache. It lasts about 24 hours, is not promised, and is shared between users only in Enterprise and above.

### `Query exceeded limit for bytes billed: N. M or higher required.`

The limit works. Look at M first. Is it the normal size of this query? Then the limit is too low. Is it ten times more? Then a filter is missing. For clustered tables M is an upper estimate, so leave room.

### `Custom quota exceeded: Your usage exceeded the custom quota for QueryUsagePerUserPerDay`

One user or service account is done until midnight Pacific Time. **Do not raise the quota first.** Run script 1, and find out what ate it. If it says `QueryUsagePerDay`, the whole project has stopped, also the pipelines. That is the sign that people and pipelines need separate projects.

## C. Editions and slots

### We pay for many more slots than we use

- **Cause:** single short queries. Each one switches on slots in steps of 50, and by default they stay for a minute. A query of 5 seconds with 400 slots is paid like 60 seconds.
- **Prove:** script 3 shows a low percentage, and the number of jobs is high.
- **Repair (changes):** run small jobs together at one time. Lower the maximum. Or switch on fluid scaling.
- **Trap:** a larger maximum makes this worse, although each query gets faster.

### We have a reservation, and still get an on-demand bill

Check in this order:

1. The project is not assigned, and nobody above it in the hierarchy is. Then it is on-demand.
2. The job ran in another **region**. A reservation is valid in one region only.
3. Someone assigned the project to `none`.
4. The work has another job type. An assignment for `QUERY` does not cover background work. For example, the cleanup of fine-grained changes needs the type `BACKGROUND`, and is paid on-demand without it.

Assign at the level of the folder, so that new projects are included. That is possible from Enterprise on.

### Idle slots are not shared

Sharing needs the same region, the same edition and the same administration project. Autoscaled slots are never shared. A setting, `ignore_idle_slots`, stops a reservation from borrowing, but not from lending.

### Queries became slow after the change to slots

- **Cause:** on-demand gave up to about 2,000 slots. Your maximum is now 200.
- **Prove:** in `JOBS_TIMELINE`, `period_estimated_runnable_units` stays high: work is waiting.
- **Repair:** raise the maximum step by step, or give the important work its own reservation. Compare slot hours each time.

### Loads wait since we have a reservation

Loads and exports use a free shared pool. If someone assigned the job type `PIPELINE`, they lost that pool, and now compete for your slots. Take the assignment away, unless you need a promised time.

## D. Storage and streaming

| Sign | Cause | Repair |
|---|---|---|
| Storage doubled after the change to physical | Tables are rewritten every night. Old versions stay for 7 days, and then 7 more | Back to logical after 14 days. Or its own dataset with 2 days of time travel |
| A huge old table is never long-term | A job touches every partition, for example an `UPDATE` without a date | Limit the change to the partitions that really change |
| A table without partitions never becomes cheaper | One new row makes the whole table active again | Partitions are counted one by one |
| Clones look as large as the original | `TABLE_STORAGE` shows full size for them | The bill counts only the difference. Use `TABLE_STORAGE_USAGE_TIMELINE` |
| Temporary data stays forever | No default expiration in the dataset | Set it for new tables. Existing ones stay as they are |
| Streaming costs a lot for little data | The older REST method counts at least 1 KB for each row, and has the higher price | Use the gRPC method |

**Not clear in the docs:** one official page says that editing a description or label can bring a table back to the active price. Another says it does not. So do not change metadata on large old tables in a loop.

## E. The saving did not come

| Mistake | Effect | Better |
|---|---|---|
| A holiday week was compared | It looks like success | The same weekdays, and the number of queries beside it |
| On-demand fell, and slots rose | The cost moved | Add all five boxes together |
| The old pipeline still runs beside the new one | You pay twice | The end date of the old one is part of the change |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
