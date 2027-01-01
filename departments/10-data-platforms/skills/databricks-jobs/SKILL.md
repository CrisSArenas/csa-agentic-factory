---
name: databricks-jobs
description: "Runs Databricks jobs and Lakeflow pipelines safely in production: compute, identity, schedules, retries, timeouts, alerts, repair, backfills and deployment with bundles. Use when a Databricks job fails, is late, runs twice, writes duplicates or was skipped, when someone asks how to repair a run, schedule a notebook, choose serverless or job compute, use a service principal, or move jobs into Databricks Asset Bundles (now Declarative Automation Bundles)."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Databricks jobs

A job in production needs four things that a notebook does not: it can run twice without harm, it runs as nobody's personal account, it stops by itself, and a person hears about it when it fails. Most incidents come from one of these four missing.

## When to use

- A job or pipeline goes to production, or a review before that
- A run failed, hangs, was skipped or wrote rows twice
- Old days must be loaded again
- Jobs made by hand must move into git
- Not for the design of tables and pipelines. Use `databricks-lakehouse`
- Not for a high bill. Use `databricks-cost`
- Not for jobs that Airflow controls. Start with `airflow-dags`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Read runs, logs, settings and system tables | **Repair run** and **Run now** in production: both write data |
| `databricks bundle validate`, `plan`, `summary` | `bundle deploy` and `bundle run` to production, `deployment bind` |
| Deploy to a development target | `bundle destroy`. It deletes jobs and pipelines for good |
| | Changing the run-as identity, permissions or a schedule |

## When a run failed: the first ten minutes

1. **What was written before it failed?** Look at `DESCRIBE HISTORY` of each target table, and not only at the red task.
2. **Is a repair safe?** A repair starts each failed task again **from its beginning**. Databricks does not make tasks safe to repeat. If a task only appends, a repair doubles the part that was already written.
3. **Is the cause gone?** A retry helps with a network error. It does not help with a missing column or a missing right.
4. Then decide with the table in [decisions](references/decisions.md): repair, run again, or wait.

Known signs are in [failures](references/failures.md).

## Steps

### 1. Write the promise

Ready by when, for whom, and what happens if it is two hours late? From this follow the schedule, the timeout and who gets called.

### 2. Make each task safe to repeat

This comes before everything else. For each task, name the method:

| The task writes | Safe method |
|---|---|
| One day or one region | Replace exactly that part: `INSERT INTO ... REPLACE WHERE` |
| New and changed rows | `MERGE` on a key that is unique in the source |
| New files or events | A stream with its own checkpoint |
| To an API, mail or another database | Save an id for each item, and check it first |

The day comes in as a **parameter**. Code that asks for "today" loads the wrong day when it runs again tomorrow.

### 3. Set the identity

Run as a **service principal** with only the rights it needs. By default a job runs as the person who made it, and it stops when that person leaves. Be careful with `CAN EDIT`: who can edit the tasks can run any code with the rights of that identity.

### 4. Choose compute

Serverless first, and **standard** mode when a start of about 4 to 6 minutes does not matter. Classic job compute when serverless does not support something you need. Never all-purpose compute for a schedule. Limits are in [decisions](references/decisions.md).

### 5. Set the brakes

- **Timeout** on every job. Without one, a hanging run can go on for days.
- **Retries:** two for work that is safe to repeat, zero for everything else. On serverless you must switch off the automatic retries as well.
- **One run at a time**, with the queue on. Otherwise the second run is skipped.

Calculate the worst case: (retries + 1) x timeout. Is the promise still kept?

### 6. Make failure loud

- Alert on failure **and** on "slower than usual". A job that hangs does not fail.
- Test the alert once with a forced failure. Did a person get it?
- **The trap:** only the last tasks decide if a run counts as good. If a cleanup task with "All done" is the only last task, every run is "Succeeded with failures", and that counts as a success. No failure alert is sent.

### 7. Put it into git

Use a bundle with one target for each environment, see [bundle](references/bundle.md). In the workspace nobody edits these jobs. A change by hand is lost at the next deploy.

### 8. Prove it

In the test target: run one day twice and compare counts and sums. Stop a run in the middle, repair it, and compare again. Then watch the first two real runs.

## Done when

- The same day was run twice, with equal numbers
- A forced failure reached a person
- The job runs as a service principal, and comes from git
- Timeout, retries and queue are set on purpose, and the worst case fits the promise
- The runbook has three lines: how to repair, how to load an old day, who decides

## Common mistakes

- Pressing **Repair run** as a reflex, on a task that appends.
- Retrying everything five times. A real error then arrives five times later.
- Believing that green means correct. Green means that no last task stopped.
- Putting a pipeline into a job and expecting job parameters to reach it. They do not.
- Starting a file trigger for files that are overwritten with the same name. The trigger sees only new files.
- Loading 90 old days at once with one writer table and no limit on parallel runs.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | A run failed, hangs, was skipped or doubled data |
| [references/decisions.md](references/decisions.md) | You choose compute, retries, triggers, repair or a new run |
| [references/bundle.md](references/bundle.md) | You write or review a bundle |
| [references/example.md](references/example.md) | You want to see a complete case |
| `scripts/1_failing_jobs.sql` | Which jobs fail or wait most. Read-only |
| `scripts/2_risky_jobs.sql` | Jobs without a timeout, or that run as a person. Read-only |

Databricks publishes its own agent skills and MCP servers. Use them for live access when they are installed.

Not connected to or approved by Databricks.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
