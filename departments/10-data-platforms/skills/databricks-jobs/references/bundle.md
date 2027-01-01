# A bundle for production

Declarative Automation Bundles (the old name is Databricks Asset Bundles) keep jobs, pipelines and settings as files in git. You need the Databricks CLI.

## The smallest good layout

```
databricks.yml            name, targets, variables
resources/orders.job.yml  one file for each job
src/                      code
tests/                    tests that run without a workspace
```

## databricks.yml

```yaml
bundle:
  name: orders

include:
  - resources/*.yml

variables:
  catalog:
    description: Where the tables live

targets:
  dev:
    mode: development
    default: true
    workspace:
      host: https://dev.example.com
    variables:
      catalog: sales_dev

  prod:
    mode: production
    git:
      branch: main
    workspace:
      host: https://prod.example.com
      root_path: /Workspace/Shared/.bundle/${bundle.name}/${bundle.target}
    run_as:
      service_principal_name: 00000000-0000-0000-0000-000000000000
    variables:
      catalog: sales_prod
```

## resources/orders.job.yml

```yaml
resources:
  jobs:
    orders_daily:
      name: orders_daily
      performance_target: STANDARD
      max_concurrent_runs: 1
      queue:
        enabled: true
      timeout_seconds: 5400
      schedule:
        quartz_cron_expression: "0 15 3 * * ?"
        timezone_id: UTC
      parameters:
        - name: catalog
          default: ${var.catalog}
        - name: day
          default: "{{job.start_time.iso_date}}"
      health:
        rules:
          - metric: RUN_DURATION_SECONDS
            op: GREATER_THAN
            value: 2700
      email_notifications:
        on_failure: [data-oncall@example.com]
        on_duration_warning_threshold_exceeded: [data-oncall@example.com]
      tags:
        team: sales-data
      tasks:
        - task_key: load_orders
          max_retries: 2
          min_retry_interval_millis: 300000
          timeout_seconds: 1500
          notebook_task:
            notebook_path: ../src/load_orders.ipynb
        - task_key: build_revenue
          depends_on:
            - task_key: load_orders
          notebook_task:
            notebook_path: ../src/build_revenue.ipynb
```

Why these lines are there:

| Line | Reason |
|---|---|
| `mode: development` | Adds your name to the jobs and **pauses schedules**, so that tests do not start by themselves |
| `mode: production` with `git.branch` | Refuses a deploy from another branch |
| `run_as` | The deploying identity and the running identity are two different ones. The second needs fewer rights |
| `root_path` in a shared folder | Otherwise the files are in the folder of the person who deployed |
| `queue` | A bundle does not set it for you. Write it down instead of hoping for a default |
| `timeout_seconds` on task and job | Task: 3 tries x 25 minutes = 75 minutes, plus pauses. The job limit of 90 minutes covers that, but leaves little time for the second task. Calculate yours |
| `value: 2700` | A message after 45 minutes. A normal run takes 20 |
| `day` as a parameter | An old day is the same job with another value. Here it is the start day of the run in UTC, and the code loads the day **before** it. Write such a rule into the description of the job |

## The way to production

```
databricks bundle validate -t prod     # is the file correct?
databricks bundle plan -t prod         # what would change? Read it like a code review
databricks bundle deploy -t prod       # changes. Needs a yes
databricks bundle summary -t prod      # links to what was deployed
```

1. A pull request runs the tests and `validate`.
2. The plan is shown to the person who approves. A line with "delete" or "recreate" stops everything until someone explains it. A pipeline that is deleted can take its tables with it.
3. After the merge, the build system deploys. It logs in as a service principal with OAuth, and never with a personal token.

## Bringing in a job that exists already

1. Open the job in the workspace and switch to the YAML view. Or use `databricks bundle generate`.
2. Put it into `resources/`, and replace fixed names with variables.
3. Connect both **before** the first deploy (**changes**, ask first):

```
databricks bundle deployment bind orders_daily 123456789 -t prod
```

4. Run `plan`. It should show an update, and not a new job. Without this step you get a second job with the same schedule, and every row twice.

## Going back

Deploy the last good commit. This brings back the **jobs**, not the data. Write down separately how each table goes back: `RESTORE`, a backup, or one day loaded again.

## Secrets

Never in the YAML, not even in a variable with a default. Put them into a secret scope, and let the run-as identity read it. Do not print them: secrets are **not** hidden in the output streams of the driver on classic compute.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
