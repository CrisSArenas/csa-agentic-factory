# Example: one task runs for 141 minutes

*The company and the numbers are made up. The method and the arithmetic are real.*

## 1. The question

> "The daily customer report needs 2 h 40 m. Two weeks ago it was 24 minutes. We doubled the cluster, and it did not help."

The job reads 412 million order lines, joins them with 6 million customers, and adds up the amount for each customer. 10 machines with 4 cores each, so 40 tasks at once.

## 2. Measure first

| Run | Machines | Time | Machine hours |
|---|---|---|---|
| Yesterday | 10 | 160 min | 26.7 |
| With the larger cluster | 20 | 152 min | 50.7 |

Twice the machines, 5% faster, and almost twice the price. That alone says: the time is in something that does not run in parallel.

## 3. Find the stage

```
$ python scripts/stage_report.py eventlog_report.json --top 2
stage  share  tasks   middle     max    middle      max   name
    7   75%    200    21.0s 8460.0s    210MB  61440MB   save at report.py:58
       SKEW: one task reads far more than the middle one. Look for one key or null with most of the rows
       SPILL: 138.0 GB to disk. Partitions are too large for the memory of a task
```

One task reads 60 GB and runs for 8,460 seconds, which is 141 minutes. The other 199 need 21 seconds each. Without the large one, the stage would take 199 x 21 / 40 = about 105 seconds.

## 4. Possible causes

| Cause | If true, I would see | Found |
|---|---|---|
| One very large customer | One `customer_id` on top of the list | No. The largest has 0.02% of the rows |
| A bad machine | Another machine in each run, sometimes fast | No, always the same partition |
| Nulls in the key | One partition with all of them | **Yes** |

```
customer_id   lines         share
NULL          239,000,000   58%
8812034            81,000    0%
...
```

The large customer was our first idea, because the team knows one that orders a lot. The count took four minutes and proved it wrong.

Two weeks ago, the shop introduced orders without an account. They have no `customer_id`. All nulls go to the same partition.

## 5. Why did Spark not split it?

Adaptive execution is on, and 60 GB is far above both limits (256 MB, and 5 x 210 MB). But the plan shows no `isSkew`. The reason: after the join comes a `GROUP BY customer_id`, which uses the same distribution. Splitting the partition would destroy it and need one more shuffle. Then Spark leaves it as it is.

## 6. The choices

Each one tested with yesterday's data, written to a test table:

| Choice | Time | Remark |
|---|---|---|
| `forceOptimizeSkewedJoin=true` | 31 min | One setting. But 239 million rows still travel over the network, only to find no customer |
| `spreadNullJoinKeys.enabled` | not possible | Needs Spark 4.3, and this job runs on 4.1 |
| Salt on the key | not tested | More code, and it solves a problem that we do not need to have |
| **Separate the nulls** | **22 min** | They cannot match any customer, so they need no join |

```python
known = (lines.where("customer_id IS NOT NULL")
         .join(customers, "customer_id", "left")
         .groupBy("customer_id", "segment").agg(F.sum("amount").alias("amount")))

guests = (lines.where("customer_id IS NULL")
          .agg(F.sum("amount").alias("amount"))
          .selectExpr("CAST(NULL AS BIGINT) AS customer_id", "'guest' AS segment", "amount"))

report = known.unionByName(guests)
```

This also made a decision visible that nobody had taken. Until now, guests were one line without a name in the report. The owner of the report chose the name `guest`.

## 7. The proof

| | Before | After, middle of three runs |
|---|---|---|
| Time | 160 min | 22 min |
| Machine hours | 26.7 | 3.7 |
| Slowest task of the stage | 8,460 s | 34 s |
| Spill | 138 GB | 0 |
| Lines counted | 412,000,000 | 173,000,000 + 239,000,000 = 412,000,000 |
| Total amount | 18,540,000,000.00 | 18,540,000,000.00 |

The cluster goes back to 10 machines. The owner said yes to the change of the code and of the cluster.

## 8. So that it does not come back

- The job counts the share of null keys in each run, and warns above 70%.
- An alert when the job needs more than twice its usual time. Two weeks of slow runs had not disturbed anybody.
- A note to the shop team: new kinds of orders change the reports behind them.

## The report

> **Cause:** 58% of the order lines have had no customer since the guest orders began. All of them went to one task.
> **Proof:** one task with 60 GB, the others with 210 MB. The count of the keys.
> **Repair:** guests are added up without the join. 160 minutes became 22.
> **Not checked:** two other jobs join by `customer_id`. They read the same table, so they probably have the same problem.
> **Undo:** the former version of `report.py`.

## What to notice

- "Twice the machines, same time" was not a failed try. It was the best hint.
- The best repair was not a setting. It was the question: do these rows need this join at all?
- The sums were compared, and not only the time.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
