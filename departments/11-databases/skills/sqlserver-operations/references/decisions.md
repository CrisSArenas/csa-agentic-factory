# Decisions for SQL Server

## Which repair first?

| Order | Repair | Effect reaches |
|---|---|---|
| 1 | Update statistics for this table | One table |
| 2 | Rewrite the query: plain columns, right types, fewer rows | One query |
| 3 | Change an index | All queries on this table |
| 4 | Query Store: force a plan, or add a hint | One query, without changing the app |
| 5 | Change of the database, such as row versions | Everything in it |
| 6 | Change of the server, such as parallelism | Everybody |

Go down only if the step above is not enough.

**Forcing a plan** is a bandage. It can fail when an index disappears, and then the server silently takes another one. Write down who, why and until when. Look at `force_failures` in script 3 each week.

## Indexes

- Order: columns with equal conditions first, then one range. Everything that is only shown goes into `INCLUDE`.
- Key lookups a million times: add the missing columns to `INCLUDE`, or accept it if the query is rare.
- Before creating one: is there one that begins with the same columns? Extend that one.
- Filtered index: for a small, fixed part, such as `WHERE status = 'open'`. A parameter for this value can prevent its use.
- Columnstore: for reports over millions of rows. Not for reading single rows.
- Before dropping: the counters start at zero after each restart. Look at the date in script 4, at the month-end, and at every readable replica.

**Maintenance:** look at the page density first, and not only at fragmentation. On modern disks, fragmentation alone rarely matters. Updating statistics often brings more than rebuilding.

Rebuilding online is a feature of the Enterprise and Developer editions, and of Azure SQL. Use `WAIT_AT_LOW_PRIORITY`, so that it does not stop the others, and `RESUMABLE` for large ones.

## Settings worth looking at

| Setting | Default | Think about |
|---|---|---|
| `max server memory` | Practically unlimited | Leave room for Windows and other programs. Setup proposes a value since version 2019 |
| `cost threshold for parallelism` | 5 | Microsoft calls it a starting point, and not a recommendation. Raise it in small steps, and watch a complete business cycle |
| `max degree of parallelism` | Proposed by setup since 2019 | At most 8 for each group of processors with common memory, as a start |
| `optimize for ad hoc workloads` | Off | Useful if the cache is full of plans that were used once |
| Query Store | On for new databases from 2022 | Switch it on everywhere. Enough space, and capture mode `AUTO` |

Azure SQL Database does not let you set the cost threshold. Use the degree of parallelism there.

## Isolation

| Choice | Readers and writers | Price |
|---|---|---|
| Read committed with locks (default on your own server) | Wait for each other | Simple to understand |
| Read committed with row versions | Do not wait for each other | Uses tempdb. Code that used locks as a signal can break |
| Snapshot | The whole transaction sees one moment | Writers can get an error about a conflict, and must try again |
| `NOLOCK` | Nobody waits | Wrong results are possible. Only for numbers that may be wrong |

## Recovery model and backups

| Model | You can go back to | Needs |
|---|---|---|
| Full | Any second | Log backups, often. Without them, the log grows forever |
| Bulk-logged | Any second, except in intervals with bulk loads | For large loads at night, and back to full afterwards |
| Simple | The last full or differential backup | Nothing more. Good for data that can be built again |

Azure SQL makes its own backups. Look at how long they are kept: 7 days by default, and up to 35 (on the Basic tier up to 7). For years, you need the long-term policy.

## High availability

| Need | Choice |
|---|---|
| One machine may fail, and no data may be lost | Availability group with a **synchronous** replica nearby |
| A whole region may fail | An **asynchronous** replica far away, or a failover group in Azure. Some seconds of data can be lost |
| Small budget, minutes of standstill are fine | Log shipping |
| Reports away from the main server | A readable replica (license and edition!), and the reports accept a delay |

None of them replaces a backup. A wrong `DELETE` is on all replicas within a second.

## Upgrade

1. Query Store on, and collect at least a week.
2. Upgrade to a new server beside the old one, if you can. Then there is a way back.
3. Keep the old compatibility level.
4. Collect for a week, then raise the level in a quiet hour.
5. Compare in Query Store. Force or repair single queries.

After an upgrade, a database **cannot** be restored on an older version. The way back is the old server.

SQL Server 2016 reached the end of its support in July 2026. In version 2025, the Web edition no longer exists. Check your edition before you plan.

## Checked

Checked on 2026-12-31: [cost threshold](https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/configure-the-cost-threshold-for-parallelism-server-configuration-option), [degree of parallelism](https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/configure-the-max-degree-of-parallelism-server-configuration-option), [Query Store](https://learn.microsoft.com/en-us/sql/relational-databases/performance/monitoring-performance-by-using-the-query-store), [parameter sensitivity](https://learn.microsoft.com/en-us/sql/relational-databases/performance/parameter-sensitive-plan-optimization), [optimized locking](https://learn.microsoft.com/en-us/sql/relational-databases/performance/optimized-locking), [index maintenance](https://learn.microsoft.com/en-us/sql/relational-databases/indexes/reorganize-and-rebuild-indexes), [recovery models](https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/recovery-models-sql-server), [transaction log](https://learn.microsoft.com/en-us/sql/relational-databases/logs/the-transaction-log-sql-server), [tempdb](https://learn.microsoft.com/en-us/sql/relational-databases/databases/tempdb-database), [what is new in 2025](https://learn.microsoft.com/en-us/sql/sql-server/what-s-new-in-sql-server-2025).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
