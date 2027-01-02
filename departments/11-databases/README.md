# 11 Databases

Chooses, designs, tunes, runs and rescues databases, with a specialist for each engine.

**Data is gone right now?** Open `database-recovery` first, and change nothing until then.

| You want to | Use |
|---|---|
| Choose an engine, or plan work with several | the `database-lead` agent |
| Make a PostgreSQL query fast | `postgres-tuning` |
| Run PostgreSQL: locks, vacuum, replication, upgrades | `postgres-operations` |
| Run MySQL or MariaDB | `mysql-operations` |
| Run SQL Server or Azure SQL | `sqlserver-operations` |
| Design documents and indexes in MongoDB | `mongodb-design` |
| Build a cache, lock, limit or queue | `redis-design` |
| Build or improve search by words | `search-design` |
| Search by meaning, and measure it | `vector-search` |
| Get data back, or test that you could | `database-recovery` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the postgres-tuning skill. This query is slow: ... Look at the plan before you propose an index.

> Use the database-recovery skill. Someone deleted rows at TIME. Change nothing yet.

> Use the database-recovery skill. Could we really restore, and how long would it take? Try it in an empty place.

> Use the database-lead agent. We need a database for WHAT. What is the simplest one that fits?

## The agents

| Agent | Job |
|---|---|
| `database-lead` | Chooses database engines, plans database work and splits it between the engine specialists. |
| `mongodb-specialist` | Designs document models, indexes, transactions, replica sets and shard keys for MongoDB and Atlas, and repairs slow or growing collections. |
| `mysql-specialist` | Designs, tunes, operates and repairs MySQL and MariaDB, including InnoDB, replication, table changes without downtime and upgrades. |
| `postgres-specialist` | Designs, tunes, operates and repairs PostgreSQL, on your own servers and as a cloud service. |
| `redis-specialist` | Designs caches, locks, limits, counters, queues and streams with Redis or Valkey, and repairs memory, latency and cluster problems. |
| `search-vector-specialist` | Builds search by words, by meaning or both with Elasticsearch, OpenSearch, pgvector and vector stores, and measures whether the results are good. |
| `sqlserver-specialist` | Designs, tunes, operates and repairs SQL Server, Azure SQL Database and Managed Instance with waits, Query Store and plans. |

Tables and keys are designed in [data engineering](../02-data-engineering/README.md). Warehouses are in [data platforms](../10-data-platforms/README.md).

## Scripts

Most kits bring scripts that only read: what blocks, what costs the time, what is not used, and if you could restore. Each one says at the top which question it answers and which rights it needs.

## Install only this department

In Claude Code:

```
/plugin install csa-databases --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
