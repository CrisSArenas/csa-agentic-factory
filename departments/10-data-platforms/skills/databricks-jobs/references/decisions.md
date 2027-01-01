# Decisions for jobs in production

## Repair, run again, or wait?

```
Did the failed task write anything? (DESCRIBE HISTORY of its targets)
|-- no  -> repair
`-- yes -> Is the write safe to repeat (replace, merge, checkpoint)?
           |-- yes -> repair
           `-- no  -> clean up that part first, with a yes from the owner, then repair
Is the cause still there (missing right, missing column, source is down)?
`-- yes -> wait and repair the cause. A repair now only costs time
```

What a repair does, in detail:

| Fact | Result for you |
|---|---|
| It runs the unsuccessful tasks and everything that depends on them | Good tasks are not repeated |
| It uses the **current** settings | You can correct a path or a parameter first |
| The task graph must be the same as in the old run | After adding a task, you need a new run |
| It works only for jobs with two or more tasks | A job with one task: **Run now** |
| One part of a `For each` task cannot be repaired alone | All parts must be safe to repeat |

## Which compute?

| Work | Choose | Because |
|---|---|---|
| Batch at night or each hour | Serverless, standard mode | Same result, fewer DBUs. Starts after about 4 to 6 minutes |
| Every few minutes, or someone waits | Serverless, performance mode (the default) | Starts in less than a minute |
| SQL or dbt | SQL warehouse, serverless if possible | It is the recommended type for these tasks |
| R, RDD code, own containers, init scripts, Spark settings that are not on the list | Classic **job** compute | Serverless does not support them |
| One run longer than 7 days | Classic, or smaller parts | Serverless ends a run after 7 days |
| A stream that runs all the time | A pipeline with a continuous job, or classic | Serverless jobs accept only `availableNow` |

Test standard mode with the real schedule, not with extra runs by hand. An extra run of a production job can write data twice.

On serverless, a query has **no** time limit by default. The timeout of the job still works. So set it.

## How many retries?

| Task | Retries | Also |
|---|---|---|
| Safe to repeat, fails through network or cloud | 2, with some minutes between | The timeout counts for **each** try |
| Safe to repeat, fails through data | 0 | The same data gives the same error |
| Must happen at most once (payment, mail) | 0 | On serverless also set `disable_auto_optimization: true`. Otherwise the platform may retry by itself |
| Continuous job | Not set by you | It starts again by itself, with longer and longer pauses |

**Calculate it.** Timeout 60 minutes, 2 retries: the worst case is 3 x 60 = 180 minutes, plus the pauses. If the data must be ready at 7:00 and the job starts at 5:00, this plan is broken, although each number looks fine.

## Which method makes a write safe?

| Method | Use it for | Careful |
|---|---|---|
| `REPLACE WHERE day = ...` | One closed part of a table | An **empty** source can delete the part. Check the row count before |
| `REPLACE USING (col)` | Replace all rows with the same value of a column | An empty source deletes nothing, so an emptied day keeps its old rows |
| `MERGE` on a key | Changes | Fails when the source has a key twice. That is good: it shows a real problem |
| Stream with a checkpoint | Files, events | One checkpoint for each stream. Never share or delete it |
| `foreachBatch` | Several targets in one stream | It runs **at least** once. Give `txnAppId` and `txnVersion` for each Delta write. After a new checkpoint, use a new `txnAppId`, or good data is taken for a repeat and skipped |
| `append` | Only behind a checkpoint | Never in a task that can be repaired |

## What starts the job?

| Trigger | Good for | Know this |
|---|---|---|
| Schedule | Fixed times | Write the time zone. Choose UTC, or you get the day with 23 hours |
| File arrival | Files at odd times | Looks about once a minute. Only **new** names count. Without file events on the storage: at most 10,000 files in the place and 50 such jobs in a workspace |
| Table update | "When the source table is new" | Better than guessing a time |
| Continuous | Streams | One run only, and no dependencies between tasks |
| Another tool | One place controls everything | Save the run id. Runs sent by `runs/submit` have no job, and are harder to find later |

For files that come in groups: wait until nothing new has come for 60 seconds, and then start one run.

## Loading old days

1. The job takes the day as a parameter, and one day is safe to repeat.
2. Try **one** old day, and compare it with the source.
3. Use **Run backfill** with the same step as the schedule, for example one day. It allows up to 100 runs at a time.
4. Limit parallel runs. Two days that write to different rows are fine. Two that touch the same rows will conflict.
5. Jobs with a pipeline task do not run in parallel, and the pipeline does not get the parameter.

More about the method: `backfill`.

## Who may do what

| Person or program | Right |
|---|---|
| Everyone in the team | `CAN VIEW` |
| On call | `CAN MANAGE RUN`: start, stop, repair. With it, people can also start a run with **other parameters**. A default value is no protection |
| Nobody in daily work | `CAN EDIT` and `CAN MANAGE` in production |
| The deployment | The one identity that changes jobs |
| The job itself | A service principal that can write only to its own schemas |

A group cannot be the **owner** of a job. So use a service principal as owner, and groups for the other rights.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
