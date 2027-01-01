---
name: spark-tuning
description: "Makes Apache Spark jobs faster, cheaper and stable on any platform: reading plans and the UI, partitions, shuffle, skew, joins, memory, adaptive execution, small files and streaming state. Use when a Spark or PySpark job is slow, one task never finishes, executors are lost, there is an OutOfMemoryError, a FetchFailedException or spill, a broadcast times out, or a stream falls behind."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Spark tuning

A slow Spark job is almost never slow everywhere. One or two stages take most of the time, and in them often one task. So find that place first. Changing settings before you have found it is guessing with an expensive machine.

## When to use

- A job is slow, became slower, or costs too much
- Executors are lost, or the job fails with a memory error
- One task runs for an hour after all others are done
- A stream falls behind, or its state grows
- Not for choosing tables, clusters or prices of one product. For that, use the specialist of the platform
- Not for SQL in a normal database. Use `sql-tuning`

## Safety first

Free to do: `EXPLAIN`, reading the UI, the history server and event logs, and a test run that writes to a place of your own. Needs a yes from the owner: writing to the real table, changing a shared cluster, rewriting or compacting tables, and deleting a streaming checkpoint. Deleting a checkpoint means that the stream forgets what it has read.

`count()`, `show()` and `collect()` on a large table cost money too. They run the whole plan.

## Steps

### 1. Write down the measure

How long now, how long before, with how much data, on which cluster, and how fast must it be? Save the run id. Without a number from before, no change can be proven.

**Did it become slow suddenly?** Compare a fast and a slow run first: data size, number of files, plan, version, cluster. The difference is usually there, and you need no tuning at all.

### 2. Find the stage

In the UI, open the SQL tab, then the longest query, then its slowest stage. Or read the event log:

```
python scripts/stage_report.py EVENT_LOG --top 5
```

It sorts the stages by time and marks skew, spill, memory pressure and tiny tasks. Logs are compressed by default, so unpack them first.

**If no stage is busy,** the time is somewhere else: waiting for machines, listing thousands of files, or Python code on the driver. Look at the gaps in the timeline.

### 3. Compare the middle task with the slowest one

This one comparison separates most cases:

| In the stage | It is | Go to |
|---|---|---|
| The slowest task has much more **data** | Skew | Step 5 |
| The slowest task has the same data | A bad machine, an expensive row or a slow file | [failures](references/failures.md) |
| All tasks are slow, with spill | Partitions too large | Step 6 |
| Thousands of tasks, each under 0.2 seconds | Too many files or partitions | Step 7 |
| All tasks are slow, no spill, much input | It reads too much | Step 4 |
| All tasks are slow, little data | Python functions, or heavy calculation | [decisions](references/decisions.md) |

### 4. Read less

Look at the plan with `EXPLAIN FORMATTED`. At each scan, check three things: are `PartitionFilters` filled, are `PushedFilters` filled, and does `ReadSchema` have only the columns you need? A function or cast around the filter column often empties them.

This is the cheapest win. It removes work instead of making it faster.

### 5. Repair skew at its cause

Count the rows per key, and look at the top ten. Then, in this order:

1. Is it a **null, an empty text or a test value**? Remove it or treat it separately. This is very often the answer.
2. Is the other side small enough to broadcast? Then there is no shuffle, and no skew.
3. Is it a join that adaptive execution can split? It works for sort-merge joins, and only when a partition is above 256 MB **and** above 5 times the middle one. Look for `isSkew=true` in the final plan.
4. Only then add salt to the key. It makes the code harder for everyone after you.

### 6. Make the pieces fit

Aim for shuffle partitions of about 100 to 200 MB, as a rule of thumb. Number of partitions = shuffle size of the stage / target size. With 200 GB and 128 MB that is 1,600, and not the default of 200.

Adaptive execution (on by default) makes too many small pieces larger. It does not split large ones in a normal aggregation. So start rather high, and let it combine them.

### 7. Repair the files

Many small files cost time at each read. Write with the `REBALANCE` hint, or compact the table with the tool of its format. Then change the job that creates them. Otherwise you compact forever.

### 8. Memory last

Read **which** memory is full before you add any: the driver, the heap of an executor, or the part outside the heap, where Python lives. Each has its own setting, see [failures](references/failures.md). More memory hides skew for some weeks.

### 9. One change, same data, three runs

Write a table: change, time, task time in total, spill, cost. Take the middle of three runs. Keep what helped, and take back everything else, so that nobody inherits twelve settings without a reason.

Compare the **result** too: number of rows and one sum. A faster job with other numbers is a broken job.

## Done when

- The slow stage and its cause are named, with numbers from the UI or the log
- Before and after were measured with the same data
- The result is the same as before
- Settings that did not help are gone, and each one that stays has a comment

## Common mistakes

- Making the cluster larger. One task with 60 GB still runs on one core.
- Copying a list of settings from a blog. Many are defaults today, or make things worse.
- `repartition(1)` for "one nice file". All data goes through one task.
- `cache()` on everything. Cached data takes the memory that joins need.
- Trusting the plan before the run. Adaptive execution changes it. Read the final plan.
- Changing `spark.sql.shuffle.partitions` of a running stream. The old state does not fit any more.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You choose a join, a number of partitions, a cache or a state store |
| [references/failures.md](references/failures.md) | You have an error message or a sign in the UI |
| [references/example.md](references/example.md) | You want to see a case with numbers |
| `scripts/stage_report.py` | You have an event log. Reads one file, needs no Spark |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
