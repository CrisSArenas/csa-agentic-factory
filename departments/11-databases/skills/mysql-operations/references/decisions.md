# Decisions for MySQL and MariaDB

## How do I change this table?

| Change | Usual way in MySQL 8.4 and later | Watch |
|---|---|---|
| Add a column | `INSTANT` | Only a limited number of instant changes for each table: 64, and 255 from version 9.1 on. Script 5, part E counts them |
| Drop or rename a column | `INSTANT` | The app must not use the old name anymore |
| Longer `VARCHAR` | `INPLACE`, as long as the length byte does not change (255 is the border) | Across the border, the table is copied |
| Add an index | `INPLACE, LOCK=NONE` | Takes long, needs disk space, and the **replica** does it afterwards too |
| Change a type, or the character set | Copy. Writing is blocked | Use a tool |
| Change the primary key | `INPLACE`, but the whole table is rebuilt | Plan it like a copy |

Rules:

1. Always write `ALGORITHM=` and `LOCK=`. A refusal is good news.
2. Always set a short `lock_wait_timeout` first.
3. An `ALTER` of 2 hours on the source means up to 2 hours of delay on the replicas.
4. For large tables with much traffic, use a tool such as gh-ost or pt-online-schema-change. It copies in small parts, can pause, and lets you stop. Test it with your triggers and foreign keys first.
5. For changes that the old app version cannot read, follow `schema-change`.

MariaDB has its own list of instant changes. Check it there, and do not take the one from MySQL.

## Which isolation level?

| Level | Choose it when | Price |
|---|---|---|
| `REPEATABLE READ` (default) | A transaction reads several times and needs the same picture | Locks gaps between rows. More deadlocks with ranges |
| `READ COMMITTED` | Many short writes, queues, updates of ranges | Each statement sees the newest state. Needs row-based binary logs |
| `SERIALIZABLE` | Almost never | Readers block writers |

## Safe or fast commits?

| `innodb_flush_log_at_trx_commit`, `sync_binlog` | After a crash of the machine |
|---|---|
| 1, 1 | Nothing that was confirmed is lost |
| 2, 1000 | About a second of changes can be lost, and the replica may have more than the source |

Changing this is a business decision. Put it into the decision log with the name of the owner.

## Replication

| Need | Choice |
|---|---|
| Reading reports, a copy near the users | Normal replication, and accept the delay |
| A failover without lost data | Group Replication or InnoDB Cluster, or semi-synchronous with monitoring |
| Protection against `DROP TABLE` by mistake | A **delayed** replica, for example by one hour. A normal replica repeats the mistake in a second |
| A backup | None of them. Replication is not a backup |

Basics for all: GTID on, row-based binary logs, `super_read_only` on replicas, a primary key on every table.

## A good primary key

- Short, never changes, and grows: `BIGINT AUTO_INCREMENT`, or a UUID ordered by time in `BINARY(16)`.
- Not a random UUID as text. InnoDB stores the table in the order of the key. Random keys write everywhere, and each index carries the 36 letters again.

## Memory

| Setting | Start |
|---|---|
| `innodb_buffer_pool_size` | 50 to 75% of a machine that belongs only to MySQL |
| `innodb_dedicated_server` | Calculates it for you. Only if nothing else runs there |
| `max_connections` | What you really need, plus a few. Each one can use memory for sorts and joins |
| Sort and join buffers | Leave them small for the server. Raise them for one session |

## MySQL or MariaDB?

They were once the same. Today they are two products. MariaDB publishes its own [list of differences](https://mariadb.com/docs/server/editions-and-compatibility/comparisons-with-other-databases/incompatibilities-and-feature-differences-between-mariadb-12-3-and-mysql-8-4-lts).

| Topic | Difference |
|---|---|
| GTID | Different format. Replication between the two is limited |
| JSON | Stored differently |
| Optimizer, hints, system views | Grown apart. A tuned query must be tested again |
| Moving from one to the other | A migration with an export and tests. Never copy the data folder |

If you already run one of them well, stay. Choose new by support, by what your cloud offers, and by what the team knows.

## Upgrades

- There are **LTS** versions with long support, and **Innovation** versions with short support. Production belongs on LTS.
- 8.0 has reached its end. Go to 8.4, and from there to the next LTS, 9.7. Do not jump over an LTS.
- Order: check with `util.checkForServerUpgrade()` in MySQL Shell, test the app on a copy, upgrade the replicas, wait some days, switch over, then the old source.
- Going back: inside an LTS line it is possible under conditions. From one LTS to the one before, you need an export or a replica that stayed old.
- Things that break most: the login method, new reserved words, removed settings that stop the start, and changed plans.

## Checked

Checked on 2026-12-31: [online DDL](https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl-operations.html), [metadata locks](https://dev.mysql.com/doc/refman/8.4/en/metadata-locking.html), [isolation levels](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html), [deadlocks](https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlocks.html), [semi-synchronous replication](https://dev.mysql.com/doc/refman/8.4/en/replication-semisync.html), [delayed replication](https://dev.mysql.com/doc/refman/8.4/en/replication-delayed.html), [upgrade paths](https://dev.mysql.com/doc/refman/8.4/en/upgrade-paths.html), [downgrading](https://dev.mysql.com/doc/refman/8.4/en/downgrading.html), [InnoDB settings](https://dev.mysql.com/doc/refman/8.4/en/innodb-parameters.html).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
