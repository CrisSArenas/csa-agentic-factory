---
name: mysql-operations
description: "Keeps MySQL and MariaDB servers fast, safe and recoverable: slow queries, locks and deadlocks, replication that falls behind, table changes without downtime, memory and upgrades. Use when MySQL is slow, shows Lock wait timeout exceeded, Deadlock found, Waiting for table metadata lock, Too many connections, replication errors, or before an ALTER TABLE or a version upgrade."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# MySQL and MariaDB operations

InnoDB is calm and strong as long as three things are true: the data that is used all the time fits into memory, transactions are short, and every table has a good primary key. Most incidents begin where one of them stopped being true.

## When to use

- The server is slow, blocked or has no free connections
- A replica is behind or stopped
- A large table must change while people use it
- An upgrade, or a choice between MySQL and MariaDB
- Not for restoring data. Use `database-recovery`. Not for table design. Use `data-model`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| The scripts, `SHOW` commands, `EXPLAIN` | `ALTER`, `KILL`, `SET GLOBAL`, restart, skipping a replication error |
| `EXPLAIN ANALYZE` of a `SELECT` on a replica | `EXPLAIN ANALYZE` in production. It runs the query |

**`KILL` of a large transaction is not fast.** InnoDB must undo everything first, and this can take longer than the work itself. Ask how many rows it changed before you end it (script 2, part C).

Which product and version? `SELECT VERSION()`. MariaDB has the same name for many things that work differently. Use `scripts/6_mariadb.sql` there.

## Steps

### 1. First look

Run `scripts/1_overview.sql` twice, 10 minutes apart. Compare:

| Look at | Healthy | If not |
|---|---|---|
| `Threads_running` | Near the number of processor cores, or below | Many at once: locks (step 2) or one bad query (step 3) |
| `Innodb_buffer_pool_reads` against `read_requests` | Much less than 1 in 100 after warming up. A rule of thumb | The working data does not fit into memory |
| `history_list_length` | Goes up and down | Only up: an old transaction is open |
| `flush_at_commit` and `sync_binlog` | 1 and 1 | Someone exchanged safety for speed. Does the owner know? |

### 2. Is somebody waiting?

Run `scripts/2_locks.sql`. Row locks, metadata locks and old transactions are three different stories. See [failures](references/failures.md), part A. Always ask who is at the **start** of the line. Ending the ones who wait does not help.

### 3. What costs the time?

Run `scripts/4_top_statements.sql`. Then for the top ones:

```sql
explain format=tree select ...;
```

- `examined_per_call` large, `sent_per_call` small: an index is missing or wrong.
- An InnoDB index always ends with the primary key. A long primary key makes **every** index large.
- Column order: equal conditions first, then one range or the order.

### 4. Does the replica really follow?

Run `scripts/3_replication.sql` on the replica. One number for the delay is not enough: it can be 0 while the connection is broken. See part C.

### 5. Change tables without stopping the app

Write the method into the statement. Then MySQL refuses, instead of silently copying the table:

```sql
set session lock_wait_timeout = 5;
alter table orders add column note varchar(200), algorithm=instant;
```

If that is refused, try `algorithm=inplace, lock=none`. If that is refused too, use a tool that builds a copy and switches, such as gh-ost or pt-online-schema-change. See [decisions](references/decisions.md).

The short `lock_wait_timeout` matters. The default is **one year**. An `ALTER` that waits behind one long query stops everybody who comes after it.

### 6. Memory and connections

- `innodb_buffer_pool_size` is 128 MB by default. On a machine only for MySQL, 50 to 75% of the memory is a usual start.
- More connections do not make it faster. Use a pool in the app. `Too many connections` is mostly a sign of slow queries that pile up.

### 7. Upgrades

Read the path in [decisions](references/decisions.md). Run the upgrade check of MySQL Shell, practise on a copy, and upgrade the replicas first. There is almost no way back after the data was upgraded. So the way back is a replica with the old version.

## Done when

- The cause has a name and a number from a script, and not "MySQL was slow"
- Changes are in the configuration file, and not only in the running server
- Replication, free disk space, connections and old transactions have an alert
- Someone has restored a backup this quarter

## Common mistakes

- Restarting a slow server. The cache is empty afterwards, and it is slower than before.
- Skipping a transaction or writing an empty one to "repair" replication. Now two servers have different data.
- Sending reads to a replica, right after writing, and wondering about missing rows.
- Believing that `SHOW PROCESSLIST` shows the guilty one. The one who blocks is often in the state `Sleep`.
- Using `utf8`. It means three bytes, and loses some characters. Use `utf8mb4`.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | You have an error message or a sign |
| [references/decisions.md](references/decisions.md) | Table changes, isolation, replication type, upgrades, MySQL or MariaDB |
| [references/example.md](references/example.md) | You want to see a blocked shop from start to end |
| `scripts/1_overview.sql` to `6_mariadb.sql` | You need numbers. They only read |

Not connected to or approved by Oracle or MariaDB.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
