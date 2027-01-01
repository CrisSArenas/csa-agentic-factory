# Rules for data work

## Who does what

| Need | Agent |
|---|---|
| Split a data job | `data-lead` |
| Tables, keys, history | `data-modeler` |
| Batch and streaming jobs | `pipeline-builder` |
| Slow or costly queries | `sql-tuner` |
| Strange or missing numbers | `data-quality-checker` |

## Normal order

`data-model` -> `build-pipeline` -> `data-quality` -> `sql-tuning` (only if slow)

## Rules that are never skipped

1. Write "one row is one ..." before you create a table.
2. Running a job twice must not change the result.
3. Raw data is never changed.
4. Rows in = rows out + rows rejected.
5. The date is an input, never "now".
6. Money has a currency and an exact type. Times have a time zone.
7. Never change or delete production data without a backup and the owner's approval.
8. Personal data stays out of logs, tests and prompts.
9. A key is proven with a query on real data, and not claimed.
10. Before each join: how many rows on the right for one on the left? Rows are counted before and after.
11. A number counts as right when it fits to something outside of the own system.
12. Write down what you expect before you look at the result of a change.
13. A green job with zero rows is a red job.
14. Before old data is changed or sent again: who listens?

## Others nearby

| Topic | Where |
|---|---|
| Snowflake, Databricks, BigQuery, dbt, Airflow, Kafka | `10-data-platforms` |
| PostgreSQL, MySQL, SQL Server, MongoDB, Redis, search | `11-databases` |
| Data for training and checking models | `03-ai-engineering` |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
