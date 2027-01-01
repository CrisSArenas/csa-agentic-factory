# Decisions in Spark tuning

Defaults are those of Apache Spark 4.3. Platforms change some of them, so look at the Environment tab of your own run.

## How to read a plan

Read it from the bottom (or from the most indented line) to the top. Look for these words:

| In the plan | Meaning | Ask |
|---|---|---|
| `Scan` with `PartitionFilters: []` | It reads all partitions | Is there a filter that should be here? |
| `PushedFilters` | The file reader can skip parts | Empty although there is a filter? Look for a cast or function |
| `Exchange` | A shuffle: data goes over the network | Is it needed? Two in a row with the same key? |
| `BroadcastHashJoin` | The small side was copied to all machines | Good, if it is really small |
| `SortMergeJoin` | Both sides were shuffled and sorted | Normal for two large sides |
| `BroadcastNestedLoopJoin`, `CartesianProduct` | Each row against each row | Is an `=` condition missing? |
| `BatchEvalPython`, `PythonUDF` | Rows travel to Python and back | Can a built-in function do it? |
| `AdaptiveSparkPlan isFinalPlan=false` | The plan may still change | Look again after the run, in the SQL tab |

`EXPLAIN COST` shows the sizes that Spark believes. If they are far from the truth, run `ANALYZE TABLE ... COMPUTE STATISTICS FOR ALL COLUMNS`, where your table format uses it. Wrong sizes cause wrong joins.

## Which join?

```
Is one side small after its filters (some 10 to 100 MB)?
|-- yes -> broadcast it
`-- no  -> Is one key much larger than all others?
           |-- yes -> treat this key alone, then a normal join
           `-- no  -> sort-merge join. Filter and remove columns before it
```

| | Automatic when | Watch |
|---|---|---|
| Broadcast | The size is below `spark.sql.autoBroadcastJoinThreshold`, 10 MB. Adaptive execution can also choose it during the run | The side goes through the driver and into each executor. A hint works **above** the limit too, and can end in a memory error |
| Sort-merge | Both sides are large | Skew, and the cost of sorting |
| Shuffled hash | Partitions are small enough for a hash table | Less sorting, more memory |

A file of 20 MB in Parquet can be 200 MB in memory. Look at `data size` at the `BroadcastExchange` in the UI, and not at the size on the disk. Not every join type allows a broadcast of each side. If Spark ignores your hint in an outer join, this is the usual reason.

## How many partitions?

| Where | Setting | Default | Change it when |
|---|---|---|---|
| Reading files | `spark.sql.files.maxPartitionBytes` | 128 MB | Rows grow a lot after reading, for example with `explode`. Then smaller |
| After a shuffle | `spark.sql.shuffle.partitions` | 200 | The shuffle is above about 30 GB. Calculate it |
| Combining by adaptive execution | `spark.sql.adaptive.advisoryPartitionSizeInBytes` | 64 MB | See the next lines |

**A surprise:** with the default `parallelismFirst=true`, Spark does not respect the 64 MB. It combines only down to what the cluster can run in parallel, with 1 MB as the lower limit. On a busy, shared cluster the docs recommend `false`. Then you get fewer and larger tasks.

The Spark guide recommends two or three tasks for each core. One core needs memory for its own piece: a partition of 1 GB on an executor with 4 GB and 4 cores will spill.

## What does adaptive execution do, and what not?

| It does | It does not |
|---|---|
| Combine small shuffle partitions | Split a large partition of a normal `GROUP BY` |
| Change a sort-merge join into a broadcast join | Undo the shuffle that has already run |
| Split skewed partitions in a sort-merge join | Help when the skew is below 256 MB or below 5 times the middle |
| Split large pieces after `REBALANCE` | Repair skew in window functions |

Skewed aggregation: count in two steps. First by key **and** a random number from 0 to 15, then by key. This works for sums, counts, minimum and maximum. It does not work for a median or an exact `count(distinct)`.

Many null keys in an outer join: since 4.3 there is `spark.sql.shuffle.spreadNullJoinKeys.enabled`, off by default. In older versions, treat the nulls separately and add them with `UNION ALL`.

## Cache, checkpoint or write a table?

| | Use when | Price |
|---|---|---|
| Nothing | The result is used once | Calculated again at each action |
| `persist()` | Used several times **in this job**, and expensive | Takes memory from joins. Call `unpersist()` |
| A real table | Another job needs it, or you want to repeat only the second half | Storage, and a name that someone must own |

## Python

Built-in functions first. Then functions with Arrow (`pandas_udf`, `mapInPandas`). A simple Python `udf` last. Python memory is **not** in the heap of Java, so it needs room in `spark.executor.memoryOverhead`.

`toPandas()` and `collect()` bring everything to the driver. Limit or aggregate before.

## Streaming state

| Question | Rule |
|---|---|
| Does the state have an end? | Every aggregation, `dropDuplicates` and stream-stream join needs a watermark, **on the same time column**. Otherwise the state grows until the job dies |
| How long should the watermark be? | As long as the lateness you have measured. Each hour more is an hour more of state |
| Which store? | The default keeps the state in the heap of Java. With millions of keys use RocksDB, and set `...rocksdb.boundedMemoryUsage` |
| What may I change at a restart? | Filters and rate limits, yes. Grouping keys, aggregates, join type, and the number of shuffle partitions, no. They need a new checkpoint |
| Several streams with a watermark? | The slowest one decides by default. One silent source stops all results |

Choose the number of shuffle partitions **before** the first start. It is part of the state. Too many are also bad: each one is a small store that must be saved at each batch.

## Checked

Checked on 2026-12-31 with Spark 4.3: [SQL tuning](https://spark.apache.org/docs/latest/sql-performance-tuning.html), [memory](https://spark.apache.org/docs/latest/tuning.html), [settings](https://spark.apache.org/docs/latest/configuration.html), [web UI](https://spark.apache.org/docs/latest/web-ui.html), [EXPLAIN](https://spark.apache.org/docs/latest/sql-ref-syntax-qry-explain.html), [hints](https://spark.apache.org/docs/latest/sql-ref-syntax-qry-select-hints.html), [ANALYZE TABLE](https://spark.apache.org/docs/latest/sql-ref-syntax-aux-analyze-table.html), [streaming](https://spark.apache.org/docs/latest/streaming/apis-on-dataframes-and-datasets.html), [what a stream may not change](https://spark.apache.org/docs/latest/streaming/additional-information.html), [migration](https://spark.apache.org/docs/latest/sql-migration-guide.html). The flag `isFinalPlan` is described by [Databricks](https://docs.databricks.com/aws/en/optimizations/aqe).

Not connected to or approved by the Apache Software Foundation.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
