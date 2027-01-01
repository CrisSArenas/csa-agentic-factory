# 10 Data platforms

Specialists for warehouses, lakehouses and the tools around them. They know what each platform does well, what it costs, and when you do not need it.

| You want to | Use |
|---|---|
| Choose a platform, or plan work with several | the `data-platform-lead` agent |
| **Databricks:** tables and pipelines | `databricks-lakehouse` |
| Databricks: jobs in production | `databricks-jobs` |
| Databricks: rights and Unity Catalog | `databricks-governance` |
| Databricks: spend less | `databricks-cost` |
| **Snowflake:** tables and databases | `snowflake-design` |
| Snowflake: loads, streams, dynamic tables | `snowflake-pipelines` |
| Snowflake: roles, masking, sharing | `snowflake-governance` |
| Snowflake: spend less | `snowflake-cost` |
| **BigQuery:** tables and access | `bigquery-design` |
| BigQuery: spend less | `bigquery-cost` |
| **Microsoft Fabric** | `fabric-lakehouse` |
| **Redshift** | `redshift-tuning` |
| **dbt:** models and tests | `dbt-project` |
| **Airflow:** schedules | `airflow-dags` |
| **Spark:** slow or failing jobs | `spark-tuning` |
| **Kafka:** topics and consumers | `kafka-design` |
| **Delta or Iceberg** | `lakehouse-tables` |
| Move from one platform to another | `platform-migration` |

Agents: `data-platform-lead`, `databricks-specialist`, `snowflake-specialist`, `bigquery-specialist`, `fabric-specialist`, `redshift-specialist`, `dbt-specialist`, `airflow-specialist`, `spark-specialist`, `kafka-specialist`.

What a table means and how to test it is in [data engineering](../02-data-engineering/README.md). Databases of applications are in [databases](../11-databases/README.md).

## Official tools

Several of these makers publish their own skills and servers for agents. Our specialists use them when they are installed. They add what the makers cover less: which platform fits, what it costs, how to move, and how to check it.

## Install only this department

In Claude Code:

```
/plugin install csa-data-platforms --marketplace CrisSArenas/csa-agentic-factory
```

Or let the tool look at your project, and install only the specialists that fit:

```
python tools/factory.py install --to PATH/TO/YOUR/PROJECT --detect
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
