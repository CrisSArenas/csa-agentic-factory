# Airflow failures: sign, cause, proof, repair

All commands here only read, unless it says **changes**.

## First question: in which state is it?

The state names the part that is responsible. Look there, and nowhere else.

| State | It waits for | Look at |
|---|---|---|
| none | Tasks before it, or the run itself | Graph, trigger rule, `depends_on_past` |
| `scheduled` | A free place: pool, `max_active_tasks`, `parallelism` | Part B |
| `queued` | A **worker** that takes it | Part C |
| `running`, but nothing happens | The code, or a worker that died | Part D |
| `deferred` | A trigger in the triggerer | Part E |
| `up_for_reschedule` | The next look of a sensor, or a retry policy | Normal |
| `upstream_failed`, `skipped` | Nothing. It is over | The first task that failed or skipped |

This command says why the scheduler does not start a task:

```
airflow tasks failed-deps DAG_ID TASK_ID RUN_ID
```

## A. The Dag does not appear, or does not start

| Sign | Cause | Proof and repair |
|---|---|---|
| Not in the list | An import error | `airflow dags list-import-errors` |
| Not in the list, and no error | The file does not contain the words `airflow` and `dag`, or the Dag processor does not run | `airflow jobs check --job-type DagProcessorJob`. In Airflow 3 it is a process of its own |
| A new file appears only after minutes | Folders are searched every 300 seconds by default (`refresh_interval`) | Wait, before you search for an error |
| It comes and goes | Reading takes longer than 30 seconds (`dagbag_import_timeout`), or the names of generated Dags change | `time python my_dag.py`, several times. Same names each time? |
| It is there, but never starts | It is paused. New Dags are paused by default | The switch in the UI. Unpausing **changes** |
| The version number grows all the time | Something in the file is different at every parse: a clock, a random value, an unsorted list | `scripts/dag_lint.py` finds clocks |
| `AirflowDagDuplicatedIdException` | Two files use the same `dag_id` | Search for the id |

## B. Stuck in `scheduled`

No worker has heard of the task yet. This is waiting in line, and nothing fails because of it.

| Cause | Proof |
|---|---|
| The pool is full, or has 0 slots | `airflow pools list`, and the page with the slots in use |
| 16 tasks of this run are active (`max_active_tasks`) | Count them in the grid |
| `parallelism` of the scheduler is reached | Count all running and queued tasks |
| The scheduler is down or slow | `airflow jobs check --job-type SchedulerJob`, or `/api/v2/monitor/health` |

## C. Stuck in `queued`

The task was handed over, and no worker took it. After **600 seconds** (`task_queued_timeout`) Airflow takes it back and tries again. If that keeps happening, the task fails, and there are **no logs**, because no code ever ran.

| Cause | Proof | Repair |
|---|---|---|
| All worker slots are busy | Running tasks = number of slots | See who holds them. Often sensors |
| `parallelism` is higher than the real slots | Compare both numbers | Bring them together. Then tasks wait in `scheduled`, where nothing times out |
| The workers listen to another queue | The `queue` of the task against the start command of the worker | Correct the name |
| Workers are down, or cannot reach the broker or the API server | Worker logs, pod status | Repair them. For pods: `kubernetes-troubleshooting` |
| Pods cannot be placed | Events in the cluster: `Insufficient cpu` | Smaller requests, or more nodes |

**Trap:** raising `task_queued_timeout` removes the message and not the cause. It is right only if long waiting is normal and accepted.

## D. Running, or failed in a strange way

| Sign | Cause | Proof and repair |
|---|---|---|
| Logs stop in the middle of a line, later "heartbeat timeout" | The worker was killed, most often for memory. Airflow notices after 300 seconds | Logs of the machine: OOM, eviction, scale down. Older texts say "zombie task" |
| `Executor ... reported that the task instance ... finished with state ...` | Two parts of Airflow disagree. The message names no cause | Look for the kill, a parsing error on the worker, or a person who changed the state |
| `AirflowTaskTimeout` | `execution_timeout` was reached | Compare with the duration of the last 30 runs. Did it grow slowly? |
| Runs for hours, no limit | There is no default limit | Set `execution_timeout`. Look at what the other system does |
| The run is green, but a task failed | The last task has `all_done`. The state of the run comes from the last tasks only | Use setup and teardown, or a "watcher" task with `one_failed` after all others |
| Everything after a branch is skipped | `all_success` does not accept a skip | `none_failed_min_one_success` at the place where they meet |

## E. Waiting forever

| Sign | Cause | Proof |
|---|---|---|
| Many tasks `deferred`, and none continues | No triggerer runs, or one trigger blocks all others | `airflow jobs check --job-type TriggererJob` |
| The sensor ends with `AirflowSensorTimeout` | The thing did not come in time. It is not retried | Ask for the source. Do not raise the number first |
| The consumer of an asset never starts | One of several assets had no update, or the producer was skipped. A skip is no update | The asset page shows the last event of each |

## F. The wrong data

| Sign | Cause | Repair |
|---|---|---|
| Zero rows since the upgrade to Airflow 3 | A cron string has an interval without length. "From start to end" is empty | `CronDataIntervalTimetable`, or calculate the day from `logical_date` |
| Always one day wrong | Two people mean two things with "the run of Tuesday" | Write the sentence of step 2, then choose the schedule |
| A retry gives other numbers | `now()`, "the newest file", or a plain `insert` | The date of the run. Replace instead of add |
| `xcom_pull` returns `None` | Airflow 3 reads only the own task if `task_ids` is missing | Name the task |
| A job in the other system ran twice | The worker died after starting it, and the retry started a second one | An operator with durable execution, or look for a running job by name first |
| A run started by hand loads the wrong day | The interval of manual runs is not what you typed | Use `logical_date` |

## G. The whole system is slow

1. How long does reading take? `airflow dags report` shows the time for each file. Repair the slowest three.
2. How large is the metadata database? Old runs and XComs slow it down. `airflow db clean` **deletes**: make a backup, use `--dry-run` first, and ask the owner.
3. Are there more connections than the database can carry? With PostgreSQL, put PgBouncer in front.

Sources: [troubleshooting](https://airflow.apache.org/docs/apache-airflow/stable/troubleshooting.html), [questions and answers](https://airflow.apache.org/docs/apache-airflow/stable/faq.html), [command line](https://airflow.apache.org/docs/apache-airflow/stable/cli-and-env-variables-ref.html). Checked on 2026-12-31.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
