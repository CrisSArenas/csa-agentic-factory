# Decisions for Airflow Dags

Written for Airflow 3.4. Some features are younger than 3.0, such as `AssetAndTimeSchedule` (3.4), retry policies and partitioned assets. Look them up for your version.

## What changed from Airflow 2 to 3

| Airflow 2 | Airflow 3 | What can go wrong |
|---|---|---|
| A cron string covers the time since the last run | A cron string is one moment (`CronTriggerTimetable`) | `data_interval_start` is today, not yesterday. Queries "from start to end" read **nothing** |
| `catchup` is on | `catchup` is off | Days that were missed stay missing |
| Tasks can open the metadata database | Tasks talk to the API server only | Old operators and "clever" queries fail |
| `execution_date`, `prev_ds`, `next_ds`, `yesterday_ds` | Removed. Use `logical_date` and calculate | Template errors |
| `Dataset` | `Asset`, from `airflow.sdk` | Import errors |
| `BashOperator` in the core | In the package `apache-airflow-providers-standard` | Import errors |
| SLA | Removed. Deadline Alerts, still experimental | Nobody is told about late runs |
| SubDAG | Removed. Task groups or assets | |
| The scheduler reads the files | `airflow dag-processor` must run as its own process | No Dag appears after the upgrade |

Check with `ruff check dags/ --select AIR301,AIR302`. Decide about the schedule **before** the upgrade. If you switch later, one scheduled run is skipped.

## Which schedule?

| You need | Choose |
|---|---|
| "Start at 6:00, and do something" | A cron string |
| "Each run covers exactly one day or hour, without holes" | `CronDataIntervalTimetable("0 6 * * *", timezone="UTC")`. The run starts when its interval is over |
| "When the orders table is new" | `schedule=[Asset("...")]` |
| "At 6:00, but only if the data is there" | `AssetAndTimeSchedule` (3.4) |
| "Only the partition that is ready" | `CronPartitionTimetable` and partitioned assets |
| Only by hand | `schedule=None`, written down |

Always name the time zone. At a manual start, do not trust the data interval. Use `logical_date`.

**Assets, good to know:** An update counts only if the task succeeded. With several assets, the Dag waits until **all** have a new update. If one asset changes three times in between, you still get **one** run. So the consumer must read "everything new", and not "the one update". And an asset says "a task finished", not "the data is right". Check before you publish.

## How should it wait?

| | Holds a worker slot | Needs | Good for |
|---|---|---|---|
| Sensor, `poke` (default) | Yes, all the time | Nothing | Under a minute |
| Sensor, `reschedule` | Only while it looks | Nothing | Checks every few minutes |
| `deferrable=True` | No | A running triggerer | Long waiting, many at once |
| Resumable task (3.3) | Yes | An operator that supports it | A job outside that must not be started twice |

A triggerer carries 1,000 waiting tasks by default. In the pool, deferred tasks do not count unless you switch this on. Switch it on when the system outside is the limit, and not your workers.

A sensor has **two** limits: `execution_timeout` is for one look, and `timeout` is for the whole waiting, with a default of **7 days**. When `timeout` is reached, it fails without another retry.

## Which limit for what?

| Limit | Counts | Default |
|---|---|---|
| `parallelism` | Tasks for each scheduler | 32 |
| `max_active_tasks` | Tasks in one **run** of the Dag | 16 |
| `max_active_runs` | Runs of one Dag at once | 16 |
| `max_active_tis_per_dag` | Copies of one task over all runs | none |
| Pool | Slots over all Dags | `default_pool` has 128 |
| Worker slots | What the machines can really do | Your executor |

**The rule:** the limit that fits the reason. Protect a database with a pool. Protect a table with `max_active_runs`. Protect the workers with the number of worker slots. And keep `parallelism` times the number of schedulers close to the real worker slots.

Priority helps only inside a pool that is full. It makes nothing faster.

## Retries

| Error | What to do |
|---|---|
| Network, limit of an API, busy database | Retry with a growing delay |
| Wrong password, missing right, missing table | Fail at once: `AirflowFailException`, or a rule with `RetryAction.FAIL` |
| "No free capacity now" | `RetryAction.RESCHEDULE` (since 3.4). It waits without using up a retry |
| Nothing to do today | `AirflowSkipException` |

A skip moves on to all following tasks. If a later task must run anyway, give it `none_failed` or `none_failed_min_one_success`.

## One task per file, or a loop?

Dynamic mapping (`expand`) creates one task for each item at run time.

- Good: 5 to some hundred items that take seconds or minutes, and fail alone.
- Bad: 50,000 small files. The limit is 1,024, and longer lists let the task fail. Put items together into groups of equal **size**, not of equal count.
- Set `max_active_tis_per_dag`. Otherwise one run takes all slots.
- An empty list makes the task **skipped**, and so everything after it.

## Repair old days: clear or backfill?

| | Use | Careful |
|---|---|---|
| The run exists and failed | Clear the failed task and those behind it | With versioned bundles, decide if the old or the new code runs |
| The runs never existed | `airflow backfill create` | Only for Dags with a time schedule |
| The runs exist, but the logic was wrong | Backfill with `--reprocess-behavior completed` | Readers see changing numbers. Tell them first |

```
airflow backfill create --dag-id orders --from-date 2026-11-01 --to-date 2026-11-30 \
    --reprocess-behavior failed --max-active-runs 2 --dry-run
```

`none` fills holes, `failed` adds failed runs, `completed` repeats everything. The limit for a backfill is its own: it does not respect `max_active_runs` of the Dag. And its tasks have the same priority as today's work. So start with a low number, outside the busy hours.

## Checked

Checked on 2026-12-31 with version 3.4.1: [upgrade](https://airflow.apache.org/docs/apache-airflow/stable/installation/upgrading_to_airflow3.html), [Dag runs](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html), [timetables](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html), [assets](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html), [deferring](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/deferring.html), [resumable tasks](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/resumable-tasks.html), [tasks and retries](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html), [mapping](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/dynamic-task-mapping.html), [pools](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/pools.html), [backfill](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/backfill.html), [best practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html), [troubleshooting](https://airflow.apache.org/docs/apache-airflow/stable/troubleshooting.html), [settings](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html), [supported versions](https://airflow.apache.org/docs/apache-airflow/stable/installation/supported-versions.html).

Not connected to or approved by the Apache Software Foundation. A managed service may have other limits. Look there too.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
