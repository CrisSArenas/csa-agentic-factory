---
name: sqlserver-operations
description: "Finds why SQL Server or Azure SQL is slow, blocked or full, with waits, Query Store and real plans, and keeps backups, tempdb and availability groups healthy. Use for timeouts, blocking, deadlock victim errors, a query that is suddenly slow, a full transaction log (error 9002), tempdb problems, index questions, or before an upgrade or a change of compatibility level."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# SQL Server operations

SQL Server writes down what it waits for, and Query Store remembers which plan each query had yesterday. So you do not have to guess. Ask the waits **where** the time goes, and Query Store **what** changed.

## When to use

- The server or one query is slow, or users see timeouts
- Blocking, deadlocks, a full log, a busy tempdb
- An availability group is behind, or a failover is planned
- An upgrade, a new compatibility level, or a move to Azure SQL
- Not for getting lost data back. Use `database-recovery`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| The scripts, estimated plans, Query Store reports | Forcing a plan, creating or dropping an index, updating statistics on huge tables |
| | `KILL`, `DBCC FREEPROCCACHE`, `sp_configure`, a change of the recovery model, failover |

- `KILL` starts a rollback. It can take longer than the work did, and a restart does not make it shorter. The exception is accelerated database recovery.
- Changing to the simple recovery model "to empty the log" breaks the chain of log backups. After that, you cannot restore to a point in time until the next full or differential backup.

First ask which one it is: SQL Server on your own machine, Azure SQL Managed Instance, or Azure SQL Database. Not every command exists everywhere.

## Steps

### 1. What does it wait for?

Run `scripts/1_waits.sql`. It compares two moments, one minute apart, while the problem is there. Waits since the last start mix weeks, and say little.

| Top wait | Look at |
|---|---|
| `LCK_M_...` | Blocking. Step 2 |
| `PAGEIOLATCH_...` | Reading from disk. Usually a query that reads too much, and only rarely a slow disk |
| `CXPACKET`, `CXCONSUMER` | Work in parallel. Not a mistake by itself. Look at the largest queries |
| `SOS_SCHEDULER_YIELD`, and much waiting for the processor | The processor is busy. Step 3 |
| `RESOURCE_SEMAPHORE` | Waiting for memory for sorts and hashes. A wrong estimate, mostly |
| `WRITELOG` | Many small commits, or a slow log disk |
| `PAGELATCH_...` on database 2 | tempdb |
| `HADR_SYNC_COMMIT` | The synchronous replica is slow to answer |
| `ASYNC_NETWORK_IO` | The app reads the result slowly. Not a problem of the server |

### 2. Who blocks whom?

Run `scripts/2_running_and_blocking.sql`, and find the **root**. Is it `sleeping` with an open transaction? Then the app forgot to commit. Ending the ones who wait does not help.

### 3. Which query, and did its plan change?

Run `scripts/3_query_store_top.sql`. Two questions:

- Which ones use the most processor time and reads in total?
- Is there a large gap between the best and the worst plan? Then it is probably **parameter sensitivity**: a plan that was made for a small customer and is used for a large one. See [failures](references/failures.md), part B.

Query Store is on by default only for **new** databases from version 2022 on. Is it off, or read-only because it is full? Repair that first.

### 4. Read the actual plan

From right to left: where do actual and estimated rows part? Where are the thickest arrows? Which lookups run a million times? Are there warnings about missing conversions, spills or statistics?

The green text "missing index" is an idea, and not an order. It does not know your other indexes, and it says nothing about the order of the columns.

### 5. Choose the repair

Wrong estimates, then the query, then the index, then a plan hint in Query Store, and settings at the very end. See [decisions](references/decisions.md).

### 6. Is the base healthy?

Run scripts 4 to 7 once a week:

- Could **every** database be restored to five minutes ago? (script 5)
- Why does the log not reuse its space? The column `log_reuse_wait_desc` names the reason
- tempdb, unused indexes, and the state of the availability group
- `DBCC CHECKDB` runs regularly, and someone reads the result

### 7. Prove it

The same query in Query Store, one day before and one day after: runs, average, maximum, reads. And the waits again, at the same time of day.

## Done when

- The main wait has a cause, and it is smaller after the repair
- Query Store shows the improvement for the same number of runs
- No plan is forced without a note about why and until when
- Backups and `CHECKDB` are current, and a restore was tried

## Common mistakes

- Rebuilding all indexes every night as an answer to everything. Often it only helped because it updated statistics.
- `NOLOCK` everywhere. It can read rows twice, miss rows, or show data that was never committed.
- Setting the degree of parallelism to 1 because of `CXPACKET`.
- Clearing the whole plan cache in production to repair one query.
- Shrinking the log or the database every night. It grows again, and breaks the order of the indexes.
- Letting SQL Server take all the memory. Set an upper limit.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | You have an error number or a sign |
| [references/decisions.md](references/decisions.md) | Repairs, indexes, settings, isolation, high availability, upgrades |
| [references/example.md](references/example.md) | You want to see a sudden slowdown from start to end |
| `scripts/1_waits.sql` to `7_availability_groups.sql` | You need numbers. They only read |

Not connected to or approved by Microsoft.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
