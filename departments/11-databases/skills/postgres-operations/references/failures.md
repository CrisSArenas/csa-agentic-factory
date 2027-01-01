# PostgreSQL failures: sign, cause, proof, repair

Commands only read, unless it says **changes**. Ask the owner before you run one of those.

## A. Everything hangs, but the server is not busy

**Cause:** one session holds a lock, a second one wants a stronger lock, and all later queries stand in line behind the second. Often the first is idle in a transaction, and the second is a migration.

**Prove:** `scripts/2_who_blocks.sql`. Look at rows with `blocker_is_root = true`, and follow the line to its start. `pg_blocking_pids` also lists sessions that are only *ahead in the line*. So a migration that holds nothing yet can appear as a blocker of fifty readers.

**Repair:**

1. If a waiting migration is in the middle, cancel **it** first. That usually frees the readers at once, and loses nothing.
2. Then deal with the root. `pg_cancel_backend(pid)` stops a running query. It does nothing for a session that is idle in a transaction. That one needs `pg_terminate_backend(pid)`. Both are **changes**, and the open work is rolled back.
3. Against the next time: `idle_in_transaction_session_timeout` for the app role, and `lock_timeout` in every migration.

| Message | Meaning |
|---|---|
| `canceling statement due to lock timeout` | Your protection worked. Nothing was changed. Try again later |
| `deadlock detected` | Two sessions took the same things in a different order. One was ended. Repair the order in the code, and let the app retry |
| `canceling statement due to statement timeout` | Not proof of a lock. The query may simply be slow |
| `terminating connection due to idle-in-transaction timeout` | The app held a transaction open while it did something else |
| `out of shared memory` with a hint about `max_locks_per_transaction` | Too many objects locked at once, such as thousands of partitions in one transaction. It is **not** a lack of memory |

## B. No more connections

`FATAL: sorry, too many clients already`, or `remaining connection slots are reserved for roles with ...`

| What the overview shows | Cause | Repair |
|---|---|---|
| Most are `idle` | Each copy of the app opens its own pool, and there are many copies | Put a pooler between, or make the app pools smaller. Count: copies x pool size must stay under the limit |
| Many `idle in transaction` | The app forgets to end transactions, or calls another service inside one | Repair the code. A timeout limits the damage |
| Many `active`, waiting for locks | Part A | Repair the lock |
| Many `active`, really working | Too much or too slow work | `postgres-tuning` |

**Trap:** raising `max_connections` needs a restart, and a standby must have the same or a higher value first, or it stops answering queries. It also hides the cause for a week.

**To get in at all:** three slots are kept for superusers by default. That is why the app must never log in as one.

## C. The disk fills

Find out **which** folder grows. Three answers, three repairs:

| Grows | Cause | Proof | Repair |
|---|---|---|---|
| `pg_wal` | A slot without a reader | Script 4, part B: `active = false` and a large `wal_kept` | Ask the owner of the consumer. Start it again, or drop the slot (**changes**, and that consumer needs a new full copy) |
| `pg_wal` | The archive command fails | Part C: `fails_now = true` | Repair the target: full, login expired, or wrong path. The old files go by themselves afterwards |
| Tables | Dead rows that may not be removed | Script 3, part A | Close the old holder, then vacuum |
| Temporary files | A query sorts or hashes more than fits into memory | `temp_bytes` in `pg_stat_database` rises | Find the query. `temp_file_limit` is the safety belt |
| The log folder | Error messages in a loop, or every statement is logged | Size of the log files | Repair the source of the messages |

Nothing helps, and minutes are left? Make the volume larger. If that is impossible, stop the writers. Never delete in `pg_wal`.

## D. Transaction IDs run out

```
WARNING:  database "shop" must be vacuumed within 99985967 transactions
ERROR:  database is not accepting commands that assign new transaction IDs to avoid wraparound data loss
```

The warning starts 100 million before the end. Below 3 million, new writes are refused. Reading still works.

**First, a false alarm:** an autovacuum with `(to prevent wraparound)` in its text is normal. It starts at an age of 200 million by default, and the limit is about 2.1 billion. But unlike a normal autovacuum it does not step aside for your DDL, so a migration can wait for it.

**When it is real**, the order from the manual matters:

1. End old prepared transactions (`pg_prepared_xacts`).
2. End old open transactions.
3. Drop slots that are not used any more.
4. Run plain `VACUUM` in that database, as a superuser. To save time, take the oldest tables first (script 3, part C).
5. Afterwards find out why autovacuum did not manage.

**Wrong advice that is still around:** going into single-user mode, `VACUUM FULL` and `VACUUM FREEZE`. The manual advises against all three here. `REPACK` is no help either. It rewrites everything, and takes longer than a vacuum.

For **multixact** IDs the same warnings exist. Many sessions that lock the same parent rows use them up. Slots do not matter there.

## E. The standby has a problem

| Sign | Cause | Repair |
|---|---|---|
| `canceling statement due to conflict with recovery` | The primary removed rows that a report on the standby still reads. The standby waits 30 seconds by default, then it cancels | For a report server: raise `max_standby_streaming_delay` and accept lag. Or switch on `hot_standby_feedback`, and accept more dead rows on the primary |
| `not_sent` grows | The network, or the sender is overloaded | Compare with the amount of WAL per second |
| `not_replayed` grows, the rest is fine | Replay is slower than the writes, or waits for a long report | Look for a canceled-or-waiting report on the standby. Shorten it, or use a second standby |
| `requested WAL segment ... has already been removed` | It was away too long, and nothing kept the files | Get the files from the archive, or build the standby again |
| Slot shows `wal_status = lost` | The limit was reached. This is the limit doing its job | Build that consumer again. Ask why nobody saw the alert |
| `replay_lag` is large on a quiet system | It can show the last measured value for a short time | Compare the positions in bytes instead |

Logical replication copies neither DDL nor large objects, and not the ongoing changes of sequences. After a switch, set the sequences, or the first insert fails with a duplicate key.

## F. A migration left something behind

| Sign | Cause | Repair (**changes**) |
|---|---|---|
| `\d table` shows `INVALID` at an index | `CREATE INDEX CONCURRENTLY` failed or was canceled | `DROP INDEX CONCURRENTLY name`, then build it again |
| Name ends with `_ccnew` | A concurrent `REINDEX` was stopped in the middle | Drop it, and repeat |
| Name ends with `_ccold` | The new index is ready, only the old one remained | Drop it. Nothing else is needed |
| The concurrent build never ends | It waits for all older transactions, also those that do not use the table | Script 3, part A. Close the old one |
| A failed **unique** concurrent index rejects new rows | It may already enforce the rule although it is invalid | Drop it now, then clean the duplicates |

## G. Slow for a few seconds, again and again

- **Prove:** the log says `checkpoints are occurring too frequently`, or requested checkpoints are far more than timed ones (`pg_stat_checkpointer` from version 17).
- **Cause:** `max_wal_size` is 1 GB by default, which is small for a busy server.
- **Repair:** raise it, so that the 5-minute timer starts the checkpoints. Price: more disk, and a longer start after a crash.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
