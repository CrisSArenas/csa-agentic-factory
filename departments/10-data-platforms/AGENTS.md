# Rules for data platform work

## Who does what

| Need | Agent |
|---|---|
| Which platform, and who does what | `data-platform-lead` |
| Databricks, Unity Catalog, Lakeflow | `databricks-specialist` |
| Snowflake | `snowflake-specialist` |
| BigQuery | `bigquery-specialist` |
| Microsoft Fabric, OneLake, Direct Lake | `fabric-specialist` |
| Amazon Redshift | `redshift-specialist` |
| dbt | `dbt-specialist` |
| Airflow | `airflow-specialist` |
| Spark on any platform | `spark-specialist` |
| Kafka and compatible services | `kafka-specialist` |

## Normal order

Look, read-only -> settle "one row is one ..." -> build in development -> run it twice -> test the rights with somebody who must be refused -> set limits for cost -> show it -> owner says yes -> production

## Rules

1. Ask how large the data is, and how fresh it must be, before you name a tool.
2. One writer for each table.
3. A second run changes nothing.
4. People and programs have different logins. Groups own objects.
5. Limits for cost come before the first user.
6. Prices, limits and names change. Look them up, and write down the date.
7. Anything that deletes history needs the number of days in writing from the owner.
8. Compare results by key and sum, and not only by the number of rows.
9. Measure with the real size. Take the middle of three runs.
10. What the platform can take care of by itself, it should.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
