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

Agents: `database-lead`, `postgres-specialist`, `mysql-specialist`, `sqlserver-specialist`, `mongodb-specialist`, `redis-specialist`, `search-vector-specialist`.

Tables and keys are designed in [data engineering](../02-data-engineering/README.md). Warehouses are in [data platforms](../10-data-platforms/README.md).

## Scripts

Most kits bring scripts that only read: what blocks, what costs the time, what is not used, and if you could restore. Each one says at the top which question it answers and which rights it needs.

## Install only this department

In Claude Code:

```
/plugin install csa-databases --marketplace CrisSArenas/csa-agentic-factory
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
