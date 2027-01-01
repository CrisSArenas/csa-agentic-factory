# Spark failures: sign, cause, proof, repair

The last error is often not the first. Search the log for the **first** failed task, and read its stack to the last `Caused by`.

## A. Memory

Find out which memory is full. There are four, and each has another repair.

| Sign | Which one | Typical cause | Repair |
|---|---|---|---|
| `java.lang.OutOfMemoryError: Java heap space` on an **executor** | Heap | Partition too large, skew, large broadcast, much in the cache | More partitions first. Then repair skew. `spark.executor.memory` last |
| The same on the **driver** | Driver heap | `collect()`, `toPandas()`, a broadcast, hundreds of thousands of files or tasks | Remove the `collect`. Write to storage instead |
| The job stops because of `spark.driver.maxResultSize` | Limit for results, 1 GB | Too much goes to the driver | Same as above. A higher limit moves the crash to the driver |
| The container or pod is killed, exit code 137, no Java error | Memory **outside** the heap | Python functions, Arrow, RocksDB | `spark.executor.memoryOverhead`. A larger heap makes it worse, if the container stays the same size |
| `UNABLE_TO_ACQUIRE_MEMORY` | Working memory of one task | Several large joins or sorts in one task, large rows | More partitions, fewer cores for each executor |

**How much does a task really have?** The heap minus 300 MB, times 0.6, divided by the running tasks. With 8 GB and 4 cores: (8,192 - 300) x 0.6 / 4 = 1,184 MB. And cached data takes from this too. A partition of 2 GB does not fit, and spills.

The overhead is 10% of the heap by default, and 40% for Python jobs on Kubernetes. Python jobs on other systems often need more than the 10%.

**Spill is not an error.** A few GB are fine. Act when the spill is larger than the input of the stage, or when it is in the slowest stage.

## B. One task never ends

| Proof in the stage page | Cause | Repair |
|---|---|---|
| `Shuffle Read Size` of the slowest is many times the middle | Skew | Step 5 of the skill |
| The same size, much more output rows | One key multiplies in a join: 10,000 rows on both sides give 100 million | Remove duplicates in the key before the join |
| The same size, always the same machine | A slow or broken machine | Look at the Executors tab. `spark.speculation` starts a second copy, only for tasks that may safely run twice |
| The same size, much GC time | The heap is almost full | Part A |
| One file, one task, no splitting | A `.gz` file cannot be split | Write it once in a format that can be split |

**Trap:** the bar says "199 of 200" and looks almost done. In time it may be half.

**Skew, and adaptive execution did nothing?** The usual reasons: below 256 MB, not a join but a `GROUP BY` or a window, or a split would need one more shuffle. In the last case Spark leaves it. `spark.sql.adaptive.forceOptimizeSkewedJoin=true` accepts the extra shuffle.

## C. Executors get lost

| Sign | Cause | Repair |
|---|---|---|
| `ExecutorLostFailure` | The process is gone: memory (A), a cheap machine was taken back, or scale down | The reason is in the log of YARN or Kubernetes, and not in the Spark log |
| `FetchFailedException` | A task wanted shuffle data from an executor that is gone or too busy | Look for the lost executor **before** this error. Almost never a network problem |
| The same stage runs again and again | The shuffle files were lost with the machine. After 4 failed attempts in a row the job ends | Keep a stable group of machines. With changing ones, look at `spark.decommission.enabled` |
| `No space left on device` | The local disk (`spark.local.dir`) is full of shuffle and spill | Less shuffle, then larger disks. Look for a join that multiplies |

## D. Joins

| Sign | Cause | Repair |
|---|---|---|
| A broadcast times out after 300 seconds | The "small" side is large, or slow to calculate | Look at its real size. Remove the hint. A longer `spark.sql.broadcastTimeout` is right only if the side is small but slow |
| `BroadcastNestedLoopJoin` in the plan | No `=` in the condition, or an `OR` between two keys | Two joins instead of the `OR`. For ranges, add a rounded column as the key |
| A sort-merge join although one side is small | Statistics are missing, or a function hides the size | `EXPLAIN COST`, then a hint |

## E. It is slow, but no stage is busy

| Cause | Proof |
|---|---|
| Listing many files or partitions | `metadata time` at the scan, a long pause before the first job |
| Python loops on the driver, one `count()` after the other | Hundreds of short jobs in the Jobs tab |
| Waiting for machines | `Scheduler delay`, executors appear slowly in the timeline |
| Writing: renaming or registering files after the last task | All tasks are done, and the query still runs |
| The same source is read again for each action | The same scan in several queries |

## F. After an upgrade

Since Spark 4.0, strict SQL (`spark.sql.ansi.enabled`) is on. Then `CAST_INVALID_INPUT` or `DIVIDE_BY_ZERO` stop a job that gave null before. Use `try_cast` and `try_divide` **where null is right**. Switching it off for everything hides bad data again.

Rules and settings change their names from time to time. Spark ignores unknown names in `excludedRules` without a message. So after an upgrade, check that old settings still do something.

## G. Streaming

| Sign | Cause | Repair |
|---|---|---|
| `processedRowsPerSecond` stays below `inputRowsPerSecond` | It cannot keep up | Find the slow stage, as in batch. `maxOffsetsPerTrigger` keeps the batches even, and does not add speed |
| The state grows every day | No watermark, or on another column than the grouping | Repair the watermark. This needs a new checkpoint |
| No results with a watermark | One of several sources is silent, so the time does not move | Look at the watermark in the progress of the query |
| `CONCURRENT_STREAM_LOG_UPDATE` | Two runs use one checkpoint | Stop one. One checkpoint for each stream |
| `STREAMING_STATEFUL_OPERATOR_NOT_MATCH_IN_STATE_METADATA` | Somebody changed the grouping or a stateful step | Go back to the old code, or plan a new checkpoint with a replay |
| `offsets are out of range`, `failOnDataLoss` | The stream stood still longer than Kafka keeps the data | Data **is** lost. Load the gap from somewhere else. `failOnDataLoss=false` only hides it |

Names and defaults were compared with the pages that are listed in [decisions](decisions.md). Messages of YARN, Kubernetes and of your platform differ.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
