# SQL Server failures: sign, cause, proof, repair

## A. Blocking and deadlocks

| Sign | Cause | Prove | Repair |
|---|---|---|---|
| Timeouts in the app, and the processor is quiet | One session blocks many | Script 2, root blocker | Short transactions. No calls to other systems inside one |
| The root is `sleeping` | The app lost its connection or its error handling, and never committed | `open_transaction_count` above 0, and an old `last_request_end_time` | Close it in the code, in every path. `SET XACT_ABORT ON` in procedures |
| Readers wait for writers | The normal isolation level locks for reading | `LCK_M_S` waits | Row versions: `READ_COMMITTED_SNAPSHOT`. It is on by default in Azure SQL Database, and off in SQL Server. Test it, because it uses tempdb and changes what code can see |
| One update stops a whole table | More than about 5,000 locks became one table lock | `LCK_M_IX` waits after a large update | Parts of some thousand rows. In version 2025, optimized locking can avoid this, if it is switched on |

**Error 1205, deadlock victim:** the app must run the whole transaction again. For the cause, look at the deadlock report in the `system_health` session. It names both queries and both locks. Typical repairs: the same order of tables everywhere, an index so that fewer rows are locked, and shorter transactions.

## B. Suddenly slow

### Parameter sensitivity

- **Sign:** the same procedure needs 20 ms or 40 seconds. After a restart, or after statistics were updated, it is "repaired", and then it comes back.
- **Cause:** the plan is made for the **first** value, and is used for all others.
- **Prove:** script 3: several plans, with a large gap. Compare the values with which each plan was compiled. They are in the XML of the plan.
- **Repair now:** force the good plan in Query Store. But look at which values it served. A plan that was good for small customers is a trap.
- **Repair really:** an index with which all values are fast. Or `OPTION (RECOMPILE)` for rare and heavy queries. From compatibility level 160 on, the server can keep several plans for one query by itself.

### After an upgrade or a new compatibility level

- **Cause:** a new way of estimating.
- **Prove:** Query Store, before and after. That is why you upgrade first, keep the **old** level, collect for a week, and then change the level.
- **Repair:** force the old plan for the few queries that became worse, or a hint in Query Store. Do not go back for the whole database because of three queries.

### New rows are not in the statistics

- **Sign:** slow only for "today" or for the newest ids.
- **Cause:** the statistics end yesterday. The server expects one row, and finds 300,000.
- **Repair:** update the statistics of this table after the load.

### A conversion hides the column

- **Sign:** the plan warns of `CONVERT_IMPLICIT`, and scans an index that should be searched.
- **Cause:** the app sends `nvarchar`, and the column is `varchar`.
- **Repair:** send the right type. This one line in the app often helps more than an index.

## C. The transaction log is full (error 9002)

Look at `log_reuse_wait_desc` in script 5:

| It says | Meaning | Repair |
|---|---|---|
| `LOG_BACKUP` | Full recovery model, and no log backups | Make log backups, every 5 to 15 minutes. Is point-in-time restore not needed? Then the simple model is an honest choice of the owner |
| `ACTIVE_TRANSACTION` | One transaction has been open for a long time | Script 2. Find it, and end it |
| `AVAILABILITY_REPLICA` | A replica does not take the changes | Part E |
| `REPLICATION` | Change capture or replication does not read | Look at its job. Perhaps it was switched off and not removed |

**Emergency:** add a second log file on another disk, if the owner agrees. Then repair the cause, and remove it again. Never delete the log file.

## D. tempdb

| Sign | Cause | Repair |
|---|---|---|
| `PAGELATCH` waits on `2:...` | Many sessions create temporary tables at once | Several files of **equal** size: one for each processor, and 8 at the start if there are more |
| It fills the disk | One query with a huge sort or hash, or row versions of an old transaction | Script 6 shows which of the three. Find the session |
| "Spill" warnings in plans | The estimate was too small | Repair the estimate, not tempdb |

## E. Availability groups

| Sign | Cause | Look at |
|---|---|---|
| Commits are slow on the main server, `HADR_SYNC_COMMIT` | The synchronous replica has a slow log disk or a slow network | `log_send_queue` in script 7 |
| The send queue grows | Network, or too much log at once, such as an index rebuild | Do large work in parts |
| The **redo** queue grows | The replica cannot apply it as fast. Readers there see old data, and a failover takes longer | Reports on the replica, and large index work |
| A database is not synchronized after an error | Movement was suspended | The reason is in script 7. Resume it only when you know why |
| Logins fail after a failover | Logins, jobs and linked servers live in the server, and not in the database | A list of these things, and a regular comparison |

A replica in asynchronous mode **can lose data** in a failover. Someone must know how much is acceptable, before that night.

## F. Damage

Errors 823, 824 and 825 mean that a page could not be read correctly. **825 is the early warning:** it worked only after trying again. Most people never see it, so create an alert.

1. Do not restart, and do not detach the database.
2. `DBCC CHECKDB` with all messages. Save the result.
3. Secure the log with a tail-log backup.
4. Restore from a backup, at least the damaged pages. `REPAIR_ALLOW_DATA_LOSS` does what its name says. Microsoft calls it the last resort.
5. Then find the disk, the driver or the memory that caused it. See `database-recovery`.

## G. Azure SQL

| Sign | Meaning |
|---|---|
| Error 40501, 40613 or 49918 | Temporary. The app must try again with a pause |
| Steady slowness, and a limit is at 100% | The size is too small for processor, log or reading. `sys.dm_db_resource_stats` shows an hour |
| Good in the morning, bad at noon, in a serverless or elastic pool | It wakes up, or a neighbor in the pool uses the share |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
