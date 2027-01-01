---
name: airflow-dags
description: "Designs, reviews and repairs Apache Airflow Dags: schedules, retries, assets, sensors, deferrable operators, pools, dynamic mapping, backfills and tests. Use when a Dag does not appear, does not run or runs for the wrong day, a task is stuck in queued, scheduled or running, a task failed with no logs, a backfill is planned, or someone moves from Airflow 2 to Airflow 3."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Airflow Dags

Airflow is a clock and a memory. It starts work, waits for it, and remembers what happened. It should not do the heavy work itself. Most trouble comes from two places: tasks that cannot run twice, and tasks that hold a slot while they only wait.

## When to use

- A new Dag, or a review before production
- Something does not start, hangs, fails without logs, or runs for the wrong date
- A backfill, or a move to Airflow 3
- Not for the SQL inside dbt. Use `dbt-project`
- Not for the plan of a data repair in general. Use `backfill`
- Not when one job runs once a day and depends on nothing. Cron is enough

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `airflow dags list`, `dags list-import-errors`, `dags details`, `tasks failed-deps`, `tasks render`, `pools list`, `backfill create --dry-run` | `backfill create`, clearing tasks, marking them as success, unpausing a Dag, changing pools or settings |
| `python my_dag.py`, `ruff check` | `airflow dags test` and `tasks test` with real connections: they **really run** the code |
| | `airflow db clean`, and any write to the metadata database |

Clearing a task runs it again. If it is not safe to run twice, clearing creates duplicates. Ask this first.

## Steps

### 1. Know the version

`airflow version`. Airflow 2 reached its end of life in April 2026. Airflow 3 changed things that make old advice wrong, see [decisions](references/decisions.md). Three of them cause wrong data, without any error:

- A plain cron string now gives a run **without length**: start and end of the data interval are the same moment.
- `catchup` is off by default.
- `xcom_pull()` without `task_ids` reads only the current task.

### 2. Write down what one run means

"The run of 3 March loads the orders of 2 March." Write this sentence into the docs of the Dag. Then choose the schedule that gives exactly these dates. If you cannot write the sentence, no schedule will be right.

### 3. Cut the work into tasks

A task is the smallest piece that you want to repeat alone. Load, check and publish are three tasks, because you repeat them for different reasons. Ten lines of Python that always fail together are one task.

- Pass small things between tasks: a path, a date, a count. Put data in storage.
- Never pass a local file. The next task may run on another machine.

### 4. Make each task safe to run twice

- The date comes from the run, never from `now()`.
- Write by replacing one date or partition, or with a merge. Never a plain `insert`.
- Write to a temporary place, check, then switch.
- If a task starts a job in another system, save the job id. A retry must find the running job instead of starting a second one. Resumable tasks do this (since 3.3).

### 5. Decide how it waits

| Waiting for | Use |
|---|---|
| Another Dag in the same Airflow | An **asset**: the producer names it, the consumer is scheduled by it |
| A file, a query, a job outside | A **deferrable** operator. It gives its worker slot back while it waits |
| No deferrable version exists | A sensor with `mode="reschedule"` |
| Less than about a minute | A normal sensor is fine |

A sensor in the default mode holds a slot until the end. Thirty of them can stop the whole company while every machine is idle.

### 6. Set the limits

The defaults are not meant for production: **0 retries** and **no time limit** for a task. For each Dag set:

- `retries`, with a growing delay, and a retry policy so that a wrong password fails at once
- `execution_timeout`, about three times the normal duration (a rule of thumb)
- `max_active_runs`, often 1 for Dags that write to one table
- a **pool** for each system that cannot take unlimited work

### 7. Keep the file light

The file is read again and again, by default at least every 30 seconds. Every call outside a task runs each time:

```
python scripts/dag_lint.py dags/
ruff check dags/ --select AIR3
```

The first finds lookups, clocks and network calls at the top, sensors that hold slots, and missing retries. The second finds names that Airflow 3 removed.

### 8. Test in this order

1. The file loads: `python my_dag.py`, and no lines in `airflow dags list-import-errors`
2. The logic: call the function or `execute()` directly in a unit test. No Airflow database needed
3. The dates: `airflow tasks render DAG TASK RUN` shows what the templates became
4. One whole run in a test environment, then **the same run again**. Compare the tables

### 9. Make silence visible

An alert for failed tasks is not enough. A Dag that never started sends nothing. Watch when the **data** was last updated, from outside Airflow. Deadline Alerts can help, but the docs still call them experimental.

## Done when

- The meaning of one run is written in the Dag
- The same run was done twice, and the tables are equal
- Every task has retries, a time limit and, where needed, a pool
- A test alert reached a person
- The owner knows the command for repairing one old day

## Common mistakes

- Raising `parallelism` when tasks wait. Without more workers, harmless waiting turns into failures.
- Using `data_interval_start` for "yesterday" with a cron string in Airflow 3.
- A last task with `all_done` that makes a failed run look green.
- `start_date=datetime.now()`.
- One Dag per customer, made in a loop that asks a database at every parse.
- Clearing a run from last month without asking which version of the code will run.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You choose a schedule, a way of waiting, a limit, or a backfill method |
| [references/failures.md](references/failures.md) | Something does not start, hangs or has the wrong date |
| [references/example.md](references/example.md) | You want to see a case of "stuck in queued" |
| `scripts/dag_lint.py` | Review of Dag files. Reads text only, needs no Airflow |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
