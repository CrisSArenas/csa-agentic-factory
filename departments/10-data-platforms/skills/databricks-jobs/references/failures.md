# Job failures: sign, cause, proof, repair

Start with what was written, and not with the error text. Commands here only read, unless it says **changes**.

```sql
DESCRIBE HISTORY cat.sch.target LIMIT 20;   -- who wrote, when, which job and run, how many rows
```

## Wrong data, green run

### Rows are there twice

- **Cause:** an append, plus a retry, a repair or a second start by hand.
- **Prove:** the history shows two writes with the same number of rows and the same job. In the run page, the task has two tries.
- **Repair:** write the affected part again with a replace (**changes**, ask first). Then change the task, or it happens again.
- **Trap:** on serverless you may have set no retries at all, and still see two tries. The platform retries by itself until you switch that off.

### A task failed, but no alert came

- **Cause A:** the run is "Succeeded with failures". Only the last tasks count. A cleanup task that always runs was the only last one.
- **Cause B:** the alert belongs to the job, and the task was tried again with success. A job alert is not sent for failed tries.
- **Prove:** open the run and compare the state of the run with the state of each task.
- **Repair:** let the important task be a last task too. Or add a small final task that runs on "At least one failed" and stops with an error. Add task alerts for the few tasks that matter.

### The wrong day was loaded

- **Cause:** the code uses the current date, or the schedule is in another time zone than the data. `{{job.start_time.iso_date}}` is in UTC.
- **Repair:** pass the day as a job parameter, and print it in the first line of the log.

## The run did not start

| Sign | Cause | Repair |
|---|---|---|
| `SKIPPED`, `MAX_CONCURRENT_RUNS_EXCEEDED` | The last run was still going, and the queue is off | Switch on the queue. Then ask why a run takes longer than the time between two runs |
| Queued for hours | One run at a time, and one of them hangs | Timeout. A run waits at most 48 hours in the queue |
| `WORKSPACE_RUN_LIMIT_EXCEEDED` | Too many runs in the workspace at the same minute | Do not start everything at 00:00. Spread it |
| A file came, no run | The file has the name of an old one, or the folder name is wrong | New names. An S3 or GCS folder that does not exist gives **no** error |
| Nothing since the deploy | A development target pauses all schedules | Check which target was deployed |

## The run failed

| Code or message | Meaning | Look at |
|---|---|---|
| `RUN_EXECUTION_ERROR` | Your code stopped | The first error in the task output, not the last one |
| `UNAUTHORIZED_ERROR`, `INSUFFICIENT_PERMISSIONS` | The run-as identity lacks a right | "It works for me" proves nothing: you are another identity. Check the grants of the service principal |
| `CLUSTER_ERROR`, `CLOUD_FAILURE` | The machines did not come | Quota, machine type, region. A retry is right here |
| `DRIVER_ERROR` | The driver did not answer | Often memory: `collect()`, `toPandas()`, a very large broadcast |
| `LIBRARY_INSTALLATION_ERROR` | A package could not be installed | A version that is not fixed, or a closed network |
| `INFINITE_STREAMING_TRIGGER_NOT_SUPPORTED` | A stream without `availableNow` on serverless | Set the trigger. Without one, Spark uses a trigger that serverless does not allow |
| `DELTA_CONCURRENT_APPEND` | Two writers, same rows | Overlapping runs, or maintenance by hand |
| `TIMED_OUT` | Longer than the limit | More data, a lock, or a slow source. Compare with the last ten runs before you raise the limit |

## The run hangs

- **Prove:** in the timeline, one query runs, or none at all. No query at all means that it waits for something outside: an API without a time limit, or a lock in a database.
- **Repair:** cancel (**changes**), then check what was written. Add a time limit to the call, and a timeout to the job.

## It works by hand, but not as a job

Compare these five, in this order:

1. **Identity:** the service principal and you
2. **Parameters:** what the run page shows, not what you believe
3. **Compute:** access mode, version, serverless or not
4. **Path:** relative paths are not safe in serverless jobs. Use full ones
5. **Code version:** the bundle has an older commit than your folder

A special case: a SQL query used as a task can run as the **owner of the query**, and not as the job's identity. Set its sharing to "Run as viewer".

## It became slower each week

- **Prove:** script 1 and the run list show a slow rise, without a jump.
- **Causes:** the job reads the whole table each time, small files, or a merge without a limit on the day.
- **A jump** on one day means a change: new code, new data, other compute. Find the day first. Then use `spark-tuning`.

## After a deploy

| Sign | Cause |
|---|---|
| The job exists twice | The bundle did not know the old job. Connect it with `bundle deployment bind` **before** the first deploy |
| A change made in the workspace is gone | The bundle is the truth. Put the change into git |
| Names start with `[dev ...]` | Development mode |
| The deploy refuses | In production mode the git branch must be the one in the target. Do not use `--force` to get around it. Ask why the branch is different |

## Limits of what you can see

- The run list goes back **60 days**. For longer, use `system.lakeflow`, which keeps 395 days.
- Runs longer than one hour have **several rows** in the timeline tables. Only the last row has the result. Counting rows gives too many runs.
- New rows arrive within about an hour. Do not use these tables for an alarm.

## Checked

Checked on 2026-12-31 in the official docs: [repair](https://docs.databricks.com/aws/en/jobs/repair-job-failures), [job settings](https://docs.databricks.com/aws/en/jobs/configure-job), [task settings](https://docs.databricks.com/aws/en/jobs/configure-task), [serverless jobs](https://docs.databricks.com/aws/en/jobs/run-serverless-jobs), [serverless limits](https://docs.databricks.com/aws/en/compute/serverless/limitations), [performance modes](https://docs.databricks.com/aws/en/compute/serverless/performance-modes), [identity and rights](https://docs.databricks.com/aws/en/jobs/privileges), [run status](https://docs.databricks.com/aws/en/jobs/monitor), [alerts](https://docs.databricks.com/aws/en/jobs/notifications), [conditions between tasks](https://docs.databricks.com/aws/en/jobs/run-if), [file triggers](https://docs.databricks.com/aws/en/jobs/file-arrival-triggers), [continuous jobs](https://docs.databricks.com/aws/en/jobs/continuous), [backfill](https://docs.databricks.com/aws/en/jobs/backfill-jobs), [selective overwrite](https://docs.databricks.com/aws/en/delta/selective-overwrite), [foreachBatch](https://docs.databricks.com/aws/en/structured-streaming/foreach), [job tables and codes](https://docs.databricks.com/aws/en/admin/system-tables/jobs), [bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
