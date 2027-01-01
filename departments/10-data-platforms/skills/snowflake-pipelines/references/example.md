# Example: a million orders too many

*The company and the numbers are made up. The method and the arithmetic are real.*

## The message

> "Since 14:15 the task `MERGE_ORDERS` fails: several rows for one key. I think the web shop sends orders twice. Can we set the merge so that it takes any row?"

## 1. The state

| Object | State |
|---|---|
| Pipe `raw.orders_pipe` | `RUNNING`, nothing waits |
| Append-only stream `raw.orders_stream` | Not stale, has data |
| Task `merge_orders`, every 5 minutes | Last success 14:10, then 3 failures, now suspended |
| Target `cleaned.orders` | Correct until 14:10 |

The task stops after 3 failures in a row. That was set on purpose, and it kept the damage out of the cleaned table. Nothing is changed for now.

## 2. Three possible causes

| Cause | If true, I would see | Found |
|---|---|---|
| The shop sends orders twice | Same key, **different** files | No |
| Files were loaded twice | Same file, two load times | **Yes** |
| Two changes of one order in 5 minutes | A few keys, different content | 3 keys. Normal |

```sql
select file_name, count(*) as loads, min(last_load_time), max(last_load_time)
from snowflake.account_usage.copy_history
where table_name = 'ORDERS' and last_load_time >= dateadd(day, -8, current_timestamp())
group by file_name having count(*) > 1;
```

2,016 files have two loads. The second one is always between 14:12 and 14:31 today. (We need the view here, and had to wait an hour for it. The faster table function no longer shows the loads of a pipe that was replaced.)

So the idea of the shop is wrong. And "take any row" would have hidden this.

## 3. What happened at 14:12?

The query history shows, by the same person:

```
14:05  create or replace pipe raw.orders_pipe ...     -- a new column was added
14:12  alter pipe raw.orders_pipe refresh;
```

Replacing erased the memory of the pipe. The refresh without a time then took everything from the last 7 days: 288 files a day x 7 = 2,016 files. With 500 rows in each, that makes 1,008,000 rows too many.

## 4. Repair

With a yes from the owner of the data. Raw has the columns `_file`, `_row` and `_loaded_at`.

| # | Step | Result |
|---|---|---|
| 1 | Count rows in raw that have a twin: same `_file` and `_row`, earlier load | 1,008,000 |
| 2 | Compare the twins: same content? | All equal, except for the new column. It is empty in the old rows, and the owner does not need it for the past |
| 3 | Keep a copy for 7 days: `create table raw.orders_before_fix clone raw.orders` | Done |
| 4 | Delete the **later** twin | 1,008,000 rows deleted, as expected |
| 5 | Change the merge: newest row per key first | See below |
| 6 | `execute task merge_orders`, then resume | Success |

Why step 5, when the rows are gone? The stream is append-only. It still shows the rows that were inserted and then deleted. Without the change the task would fail again.

```sql
using (
    select * from raw.orders_stream
    qualify row_number() over (partition by order_id order by updated_at desc, _loaded_at asc) = 1
) s
```

`updated_at` decides. The load time decides only between twins.

## 5. Proof

| Check | Number |
|---|---|
| Rows in the files of the last 7 days | 2,016 x 500 = 1,008,000 |
| Rows in raw for the same files | 1,008,000 |
| Keys twice in `cleaned.orders` | 0 |
| Sum of amounts for yesterday, shop and Snowflake | 1,742,904.10 and 1,742,904.10 |
| Task runs since the repair | 12 of 12 succeeded |
| The task started a second time by hand | 0 rows changed |

Were files lost between 14:05 and 14:12? `list` shows 2 files from that time. Both are in the copy history once. Good.

## 6. So that it does not come back

- The order for replacing a pipe is now in the runbook, with `modified_after` in bold.
- The right to replace pipes belongs to the deployment role only.
- `scripts/1_loads.sql` runs each morning. A file with two loads sends a message.
- The merge removes twins, so the same accident would now be harmless for the cleaned table.

## The report

> **Cause:** the pipe was replaced at 14:05 and refreshed at 14:12 without a start time. 2,016 files were loaded again.
> **Effect:** orders in the cleaned table were late from 14:10 to 16:40. They were never wrong.
> **Repair:** 1,008,000 rows removed from raw, and the merge is now safe against twins.
> **Not checked:** two exports that read raw directly. Their owners were asked to compare 14:12 to 16:40.

## What to notice

- The limit of 3 failures turned a data error into a delay.
- File name and row number in raw made an exact repair possible.
- The fastest answer, one setting for the merge, was the worst one.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
