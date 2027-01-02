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

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the data-platform-lead agent. We have HOW MUCH data, HOW MANY people, and WHICH cloud. Which platform fits, or do we need none?

> Use the snowflake-cost skill. The bill grew by a third, and nobody knows why.

> Use the databricks-jobs skill. This job failed last night. Is it safe to run it again?

> Use the platform-migration skill. We want to leave X for Y. Begin with what nobody uses.

## The agents

| Agent | Job |
|---|---|
| `data-platform-lead` | Chooses data platforms, plans platform work and migrations, and splits it between the specialists for Databricks, Snowflake, BigQuery, Fabric, Redshift, dbt, Airflow, Spark and Kafka. |
| `airflow-specialist` | Designs, writes, tests and repairs Airflow Dags and keeps the scheduler healthy, for Airflow 3, Astronomer, MWAA and Cloud Composer. |
| `bigquery-specialist` | Designs, builds, secures and repairs BigQuery: datasets, partitions, clusters, streaming, slots, cost and access. |
| `databricks-specialist` | Designs, builds, repairs and reviews work on Databricks: lakehouse tables, Lakeflow jobs and pipelines, Unity Catalog, streaming, speed and cost. |
| `dbt-specialist` | Designs, builds, tests and repairs dbt projects: layers, sources, incremental models, tests, contracts, CI and speed. |
| `fabric-specialist` | Designs, builds, secures and repairs Microsoft Fabric: OneLake, lakehouses, warehouses, eventhouses, Direct Lake, capacities and deployment. |
| `kafka-specialist` | Designs topics, keys, partitions, consumers and schemas for Apache Kafka and compatible services, and repairs lag, duplicates, lost events and rebalancing. |
| `redshift-specialist` | Designs, tunes, operates and repairs Amazon Redshift, provisioned or Serverless, with its keys, queues, Spectrum and data sharing. |
| `snowflake-specialist` | Designs, builds, secures and repairs Snowflake: databases, warehouses, pipelines, roles, sharing and cost. |
| `spark-specialist` | Makes Apache Spark jobs correct, fast and cheap by reading plans, the Spark UI and event logs, on any platform. |

What a table means and how to test it is in [data engineering](../02-data-engineering/README.md). Databases of applications are in [databases](../11-databases/README.md).

## Official tools

Several of these makers publish their own skills and servers for agents. Our specialists use them when they are installed. They add what the makers cover less: which platform fits, what it costs, how to move, and how to check it.

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `INVENTORY.csv` | `platform-migration` |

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

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
