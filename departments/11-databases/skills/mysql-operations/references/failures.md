# MySQL failures: sign, cause, proof, repair

## A. Locks

### `Lock wait timeout exceeded; try restarting transaction` (1205)

- **Meaning:** it waited 50 seconds (default) for one row. Only this **statement** was taken back. The transaction is still open, unless `innodb_rollback_on_timeout` is on. The app must roll back by itself.
- **Prove:** script 2, part A: who blocks, since when, how many rows changed.
- **Usual cause:** a transaction that stays open while the program does something else: calls an API, sends mail, or waits for a person. In the list it is `Sleep`.
- **Repair now:** ask the owner, then end the one at the start of the line. **Repair really:** no work outside the database inside a transaction.

### `Deadlock found when trying to get lock` (1213)

- **Meaning:** two transactions wait for each other. InnoDB ends one at once, and takes it back completely.
- **A few are normal.** The app must try the **whole** transaction again.
- **Many:** read the latest one in `SHOW ENGINE INNODB STATUS`. Switch on `innodb_print_all_deadlocks` to have all of them in the log.

| Pattern | Repair |
|---|---|
| The same rows in a different order | Always sort by key before you lock |
| `UPDATE` without a fitting index | It locks all rows that it **reads**, and not only those it changes. Add the index |
| Ranges and gaps under `REPEATABLE READ` | Consider `READ COMMITTED` for this work |
| `INSERT ... ON DUPLICATE KEY` from many at once | Fewer at the same time, or one writer |

### `Waiting for table metadata lock`

- **Meaning:** an `ALTER` waits for somebody who uses the table, and **everybody else** waits behind the `ALTER`, even for a simple `SELECT`.
- **Prove:** script 2, part B. The blocker may be a transaction that only read, and never ended.
- **Repair now:** stop the `ALTER`, not the readers. Traffic flows at once. Then end or wait for the old transaction, and try again with a short `lock_wait_timeout`.

## B. Slow

| Sign | Cause | Repair |
|---|---|---|
| Everything is slow, and the disk is busy | The working data does not fit into the buffer pool | Find the query that reads the most (script 4) before you buy memory |
| One query since the upgrade | The optimizer chooses another way | Compare `EXPLAIN`, run `ANALYZE TABLE`, a histogram for the column. A hint only as the last choice |
| `lock_seconds` is high, and it examines few rows | It waits. It does not work | Part A |
| `disk_temp_tables` is high | Large sorts or groups, or long text in the result | Fewer columns, an index for the order |
| Pages get slower with the page number | `LIMIT 100000, 20` reads 100,020 rows | Continue from the last id: `WHERE id > ? ORDER BY id LIMIT 20` |
| Slower over days, and the history list grows | One open transaction keeps all old versions | Script 2, part C. End it, and find the program |

## C. Replication

### The replica is behind

| Prove (script 3) | Cause | Repair |
|---|---|---|
| The receiver has everything, and the workers are busy | One huge transaction, such as a delete of 5 million rows | Small parts of some thousand rows, with pauses |
| The workers need very long for small changes | A table **without a primary key**. Each changed row is searched in the whole table | Script 5, part A. Add a key |
| Only one worker is busy | The changes cannot run in parallel | Look at `replica_parallel_workers`, and keep the order of commits |
| The receiver is behind | Network, or the source is busy | Compare the sets of transactions on both sides |
| A long `SELECT` on the replica blocks an `ALTER` | The same as a metadata lock | Time limit for reports |

### It stopped with an error

Typical: 1062 (the row exists already) or 1032 (the row is not there). Both mean: **the data is already different.** Somebody wrote on the replica, or an old crash lost something.

1. Save the message, the transaction id and the state of both sides.
2. Find the difference for this table.
3. Small and understood? Repair the row, and continue. Otherwise build the replica again from a backup.
4. Then set `super_read_only` on every replica, so that it cannot happen again.

Skipping the error hides the difference until the day of the failover.

### After a failover, some data is missing

Normal replication is **asynchronous**. The source does not wait. Semi-synchronous replication waits for one replica to receive the change, but after a timeout (10 seconds by default) it silently continues without waiting. Monitor if it is still active.

## D. Connections

| Message | Cause | Repair |
|---|---|---|
| `Too many connections` | Slow queries pile up, or a pool that is too large, times the number of app servers | Find the slow query. Calculate: app servers x pool size must stay below `max_connections` |
| `Lost connection` or `gone away` | The server closed a quiet connection, or the packet was larger than `max_allowed_packet` | The pool must test or renew connections earlier than `wait_timeout` |
| Login fails after the upgrade to 8.4 or later | The old login method `mysql_native_password` is off in 8.4 and gone in 9 | New clients, and accounts with `caching_sha2_password` |

## E. Disk

| Sign | Cause | Repair |
|---|---|---|
| The disk fills up, and the tables do not grow | Binary logs (kept for 30 days by default), or undo of an old transaction | `SHOW BINARY LOGS`. Lower `binlog_expire_logs_seconds`, but never below the time your backups and replicas need |
| The disk is full, and everything hangs | Writes wait for space | Free space elsewhere. **Never** delete files of MySQL by hand |
| Rows were deleted, and the file is as large as before | InnoDB uses the space again later | Fine. Rebuild only if you really need it back |

## F. After a crash

The server repairs itself from its redo log. If it does not start, save a copy of the **whole** data folder before you try anything. `innodb_force_recovery` is a way to get data out, and not a way to run. Values of 4 and more can damage data for good. See `database-recovery`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
