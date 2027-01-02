# Playbook: data pipeline

**Result:** a table people trust, loaded by a job that can run twice without harm.

## Say this to begin

```
Use the data-pipeline playbook. Source: WHAT, WHERE. Needed by: WHO, for WHICH decision.
Ready at: TIME, after HOW OLD at most. If it is late: WHAT HAPPENS.
Look at a week of real data before you design anything.
```

## The steps

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Who uses it, for what, how fresh? | `interview`, `data-lead` | The promise is written |
| 2 | Look at real data, also the ugly part | `data-quality-checker` | Problems are listed |
| 3 | Mark personal data | `data-privacy` | Each column has a decision |
| 4 | Design the tables | `data-model`, `data-modeler` | "One row is one ..." for each |
| 5 | **Ask:** do the definitions match what people mean? | owner | Yes |
| 6 | Build the job | `build-pipeline`, `pipeline-builder` | A second run changes nothing |
| 7 | Add checks before publishing | `data-quality` | Each check has failed once |
| 8 | Load the past | `backfill` | Totals match the source |
| 9 | Compare with the old report | `spec-check` | Every difference is explained |
| 10 | Add alerts and a guide for bad days | `observability` | Someone knows what to do |

**Needed within seconds?** Use `streaming` instead of step 6.

## Which platform skill?

| You have | Open beside step 6 |
|---|---|
| Databricks | `databricks-lakehouse`, `databricks-jobs` |
| Snowflake | `snowflake-pipelines` |
| BigQuery | `bigquery-design` |
| Fabric | `fabric-lakehouse` |
| dbt, Airflow, Spark, Kafka | `dbt-project`, `airflow-dags`, `spark-tuning`, `kafka-design` |
| Only a database and a script | Nothing more. `build-pipeline` is enough |

## Where you are needed

Step 1, because only people know what the number is for. Step 5, because "customer" and "revenue" mean different things in two departments, and no agent can decide that. Step 9, because someone must say which of two numbers is right.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| Totals are a little too high | A join multiplies rows | Count rows before and after each join. Which key is not unique? |
| Green, and the table is empty | The file came late | Check "not zero rows" before publishing |
| The second run doubles yesterday | It only appends | Replace the whole day in one transaction |
| The old report shows other numbers | Different definitions | Take one customer and one day, and compare line by line |
| Forty checks, nobody reads the mails | All checks are equal | Keep those that would stop a decision. Delete the rest |
| A new column breaks it at night | No agreement with the source | A contract of half a page: `data-quality`, the form |

## What you have at the end

A table with one sentence for "one row is ...", a job that ran twice with the same result, checks that were red once, and a page that tells someone else how to bring back a missing day.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
