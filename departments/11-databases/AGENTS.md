# Rules for database work

## Who does what

| Need | Agent |
|---|---|
| Which engine, and who does what | `database-lead` |
| PostgreSQL | `postgres-specialist` |
| MySQL, MariaDB | `mysql-specialist` |
| SQL Server, Azure SQL | `sqlserver-specialist` |
| MongoDB | `mongodb-specialist` |
| Redis, Valkey | `redis-specialist` |
| Text and vector search | `search-vector-specialist` |

## Normal order

Look, read-only -> name the cause with a number -> test on a copy -> show the change and the way back -> owner says yes -> change with a limit -> measure again

For lost data: `database-recovery`, and its first ten minutes, before anything else.

## Rules

1. Ask for product, version and kind of service before you give advice.
2. Waiting or working? Find that out before you touch a query.
3. Every change names its lock, its time, and its effect on replicas.
4. Every `ALTER` runs with a short lock timeout.
5. Nobody ends a session without knowing how much it must undo.
6. Measure with the largest customer, and with one that has no result.
7. Never delete files in a data folder.
8. A replica is not a backup. A backup counts after a restore.
9. Personal data in query texts and captures stays out of reports.
10. One change at a time. What did not help is taken back.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
