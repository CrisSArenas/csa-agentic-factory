# Decisions in PostgreSQL operations

## What locks what

Only an `ACCESS EXCLUSIVE` lock stops a plain `SELECT`. All of these need `lock_timeout`, because even a short lock must first be granted.

| You want | Careless way | Way for a busy table |
|---|---|---|
| New column | With a default that is different for each row, such as `clock_timestamp()`: rewrites the table | No default, or a constant one. That only changes the catalog |
| New index | `CREATE INDEX`: stops writes until it is done | `CREATE INDEX CONCURRENTLY`. Not inside a transaction. Slower, and can leave an invalid index |
| Index on a partitioned table | Concurrent is not supported on the parent | Build it concurrently on each partition, then create it on the parent. That last step is then only a catalog change |
| `NOT NULL` | `SET NOT NULL` reads the whole table under the strongest lock | 18 and later: add the not-null constraint as `NOT VALID`, then validate. Before 18: a `CHECK (c IS NOT NULL) NOT VALID`, validate it, then `SET NOT NULL`, which now skips the reading. Then drop the check |
| Foreign key | Reads the table, and stops writes on **both** tables | `ADD CONSTRAINT ... NOT VALID`, later `VALIDATE CONSTRAINT`. The second step allows reads and writes |
| Unique or primary key | Builds the index under the strongest lock | `CREATE UNIQUE INDEX CONCURRENTLY`, then `ADD CONSTRAINT ... USING INDEX`. For a primary key, make the columns `NOT NULL` first |
| Other type | Usually rewrites table and indexes | `varchar` to `text` is free. `int` to `bigint` is not: new column, copy, switch |
| Remove a partition | `DETACH PARTITION` takes the strongest lock on the parent | `DETACH PARTITION ... CONCURRENTLY`. Not possible while there is a default partition |
| Drop a column | Quick, but cannot be undone | First stop reading it in the code. One release later, drop it |

## Give space back: which tool?

First ask if you must. Plain `VACUUM` makes the space free **for this table**. If the table grows again next month, that is enough.

| Tool | Blocks | Needs | Take it when |
|---|---|---|---|
| `VACUUM` | Nothing | Little | Always first |
| `REINDEX CONCURRENTLY` | Nothing for long | Room for the new index | Only the indexes are too large. Very common |
| `REPACK (CONCURRENTLY)`, from 19 | Only a short moment at the end | Room for table and indexes, a primary key or replica identity, a free replication slot | The table itself is mostly empty and in use |
| `REPACK` or `VACUUM FULL` | Everything, until the end | The same room | A real maintenance window |
| Extension `pg_repack`, before 19 | Short moments | Installing an extension, room, a key | No 19 yet. Made by others, so test it for your version |

`REPACK (CONCURRENTLY)` has limits that matter: not for partitioned parents, unlogged tables or the catalog. It counts as one long transaction, so other tables collect dead rows meanwhile. A transaction with an older snapshot can see the table as **empty** afterwards. So first end the long reports.

## Which pool mode?

| Mode of PgBouncer | Good for | Price |
|---|---|---|
| `session` (the default) | Old apps that use everything | One server connection for each client. Helps only when clients come and go |
| `transaction` | Web apps with short transactions | `SET`, `LISTEN`, session advisory locks and temporary tables that must live longer break. Protocol-level prepared statements work if `max_prepared_statements` is above zero |
| `statement` | Almost nothing | No transaction with more than one statement |

Traps of transaction mode: migrations tools use session advisory locks, so give them a direct connection. A `SET search_path` or `SET role` without `LOCAL` can reach **another user's** request. In apps with many tenants that is a security hole, not a small bug.

Size of the pool: start with two to four times the processor cores in total, and measure. This is a rule of thumb. Waiting in the pool is cheaper than fighting in the server.

## How much WAL may a slot keep?

```
free space on the WAL disk at the normal peak
  minus the largest normal WAL (max_wal_size and a bulk load)
  minus 20% reserve
= max_slot_wal_keep_size
```

Divide it by your WAL per hour. That is how long a consumer may be away. If this is less than a weekend, get a larger disk, or an alert that wakes somebody.

- No limit (the default): a dead consumer takes the primary down.
- With a limit: a dead consumer loses its place, and needs a new copy. **Prefer this.** The primary matters more.
- `idle_replication_slot_timeout` (from 18) ends slots that nobody uses. It works at the next checkpoint. Good against forgotten ones.

## Synchronous or not?

| | `synchronous_commit = on`, no synchronous standby | With a synchronous standby |
|---|---|---|
| Lose the primary | The last moments can be lost | Committed work is on a second machine |
| Each commit costs | One write to the local disk | That, plus the way to the standby and back |
| The standby is gone | Nobody notices | **Commits wait forever**, if it was the only one. Use two, and `ANY 1 (a, b)` |

`synchronous_commit = off` can lose the last commits after a crash, but does not damage the data. It can be set for one transaction. That is fine for a page counter, and wrong for a payment. `fsync = off` and `full_page_writes = off` are different: they can destroy the database.

## Major upgrade: which way?

| | `pg_upgrade --link` | `pg_upgrade` with copy or clone | Logical replication to a new server |
|---|---|---|---|
| Stop | Minutes | Copy: depends on the size. Clone: minutes, if the file system can | Seconds to a few minutes |
| Way back | After the new server has started: only the backup | The old cluster is untouched | The old server, and writing back if you prepared it |
| Work | Small | Small | Large: schema by hand, sequences, large objects, a key on every table |
| Take it for | Large databases and a window | Most cases | When minutes matter and somebody has time to practice |

For every way:

1. `pg_upgrade --check` while the old server still runs. Read the release notes of **every** version in between.
2. Check each extension for the new version.
3. Checksums are on by default for new clusters since 18, and both clusters must agree. Use `--no-data-checksums` in `initdb`, or switch them on in the old one before.
4. Statistics: since 18, most are carried over. Still run what `pg_upgrade` prints at the end. Without statistics, the first hour is full of bad plans.
5. Rebuild the standbys, or follow the exact order in the manual.
6. Watch the top queries for a week. From 19, `jit` is off by default, and `max_locks_per_transaction` counts differently.

## Which version?

On 2026-12-31 versions 15 to 19 are supported. Version 14 ended on 2026-11-12. Each one gets five years. For production, many teams wait for the second or third minor release of a new major one. That is a habit, not a rule of the project.

## Checked

Checked on 2026-12-31 for PostgreSQL 19, in the official pages: [versions](https://www.postgresql.org/support/versioning/), [vacuum and wraparound](https://www.postgresql.org/docs/current/routine-vacuuming.html), [vacuum settings](https://www.postgresql.org/docs/current/runtime-config-vacuum.html), [locks](https://www.postgresql.org/docs/current/explicit-locking.html), [ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html), [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html), [REINDEX](https://www.postgresql.org/docs/current/sql-reindex.html), [REPACK](https://www.postgresql.org/docs/current/sql-repack.html), [replication settings](https://www.postgresql.org/docs/current/runtime-config-replication.html), [slots](https://www.postgresql.org/docs/current/view-pg-replication-slots.html), [hot standby](https://www.postgresql.org/docs/current/hot-standby.html), [limits of logical replication](https://www.postgresql.org/docs/current/logical-replication-restrictions.html), [pg_upgrade](https://www.postgresql.org/docs/current/pgupgrade.html), [changes in 19](https://www.postgresql.org/docs/current/release-19.html), [changes in 18](https://www.postgresql.org/docs/current/release-18.html), [PgBouncer features](https://www.pgbouncer.org/features.html) and [settings](https://www.pgbouncer.org/config.html). The messages were compared with the source code of version 19.

Not checked: limits of managed services, and `pg_repack`. Look at the page of your provider.

Not connected to or approved by the PostgreSQL project.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
