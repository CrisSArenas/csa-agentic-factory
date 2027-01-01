# The way back, for each engine

Names and limits are from the official pages. Look at the page for your version before you begin. All commands that write belong on the **new** server.

## PostgreSQL

| | |
|---|---|
| To any moment | A base backup (`pg_basebackup`, or a tool such as pgBackRest or Barman) **plus** all WAL files since then |
| One table | `pg_dump` in custom format, then `pg_restore --table`. It is the state of the dump, and not any moment |
| Trap | `pg_dump` cannot be combined with WAL |

1. Put the base backup into an empty folder.
2. Set `restore_command` and **one** target, such as `recovery_target_time = '2026-05-04 10:41:50+00'`. Always with the time zone.
3. Set `recovery_target_action = 'pause'`. Then you can look first, and go further if it was too early. Going back is not possible. For that, you begin again.
4. Create the file `recovery.signal`, and start.
5. Look. Then `SELECT pg_wal_replay_resume();` ends the pause and opens it for writing. A new **timeline** begins.

Find the moment: `pg_waldump` shows each commit with its time. Check: `pg_verifybackup` for the base backup, `pg_amcheck --heapallindexed` for tables and indexes.

## MySQL and MariaDB

| | |
|---|---|
| To any moment | A full backup **plus** the binary logs since its position |
| Trap | Binary logs are deleted after 30 days by default. Without them, you only get the state of the backup |

1. Restore the full backup. Note the position or the GTID that belongs to it.
2. Find the mistake: `mysqlbinlog --verbose --base64-output=decode-rows FILE`, around that time.
3. Play the logs until **before** it: `mysqlbinlog --stop-position=N FILE1 FILE2 | mysql`. Give all files in **one** command. Otherwise, temporary tables get lost between them.
4. Use positions, and not times, for the last step. Two things can happen in one second.
5. Skip the one bad transaction, and continue after it? Only if nothing later depends on it.

MariaDB uses `mariadb-binlog` and `mariadb-backup`.

## SQL Server

| | |
|---|---|
| To any moment | Full backup, the last differential, **all** log backups. Needs the full recovery model |
| First step | The **tail-log backup**: `BACKUP LOG db TO ... WITH NORECOVERY`. If the database is damaged: `WITH NO_TRUNCATE`. Otherwise, you lose the last minutes |

1. `RESTORE DATABASE new_name FROM full WITH NORECOVERY, MOVE ...`
2. The differential, also `WITH NORECOVERY`
3. Each log with `WITH STOPAT = '2026-05-04T10:41:50', NORECOVERY`
4. At the end `RESTORE DATABASE new_name WITH RECOVERY`. After that, no more logs can be added.

To look in between: `WITH STANDBY` lets you read, and continue afterwards. Forgot `NORECOVERY` in the middle? Start from the full backup again.

Single damaged pages can be restored alone. Logins and jobs are not in the database.

## MongoDB

| | |
|---|---|
| Atlas | Restore to a moment, if continuous backup is switched on |
| Your own replica set | A snapshot of the files, or `mongodump --oplog`, then `mongorestore --oplogReplay --oplogLimit` |
| Sharded cluster | `mongodump` with the oplog does not work there. Use coordinated snapshots, or the tool of the maker |
| Quick help | A delayed member |

## Redis and Valkey

Snapshots (RDB) give the state of the last one. The append-only file (AOF) loses about one second with the normal setting. After `FLUSHALL`, with AOF on: stop the server **at once**, before the file is rewritten, remove the last command from a **copy** of the file, and start with it. Better: keep nothing in Redis that cannot be built again.

## Elasticsearch and OpenSearch

Snapshots only. Copying data folders does not give a valid backup. Restore into a **new** index name (`rename_pattern`), compare, and then move the alias. Often, filling it again from the source is quicker and cleaner.

## Cloud services

| Service | Know before |
|---|---|
| Amazon RDS, Aurora | A restore always creates a **new** instance. New address, and you must set its security group and parameter group again |
| Azure SQL | The same: a new database. 7 days by default, up to 35. Older only with the long-term policy |
| Google Cloud SQL | Restoring to a moment creates a clone. The logs must be switched on before |
| Snowflake, BigQuery, Delta | Time travel for some days. See the skills of these platforms |

And for all: who can **delete** the backups? If it is the same account as the database, one stolen key is enough.

## Checked

Checked on 2026-12-31: [PostgreSQL recovery](https://www.postgresql.org/docs/current/continuous-archiving.html), [recovery target](https://www.postgresql.org/docs/current/runtime-config-wal.html#RUNTIME-CONFIG-WAL-RECOVERY-TARGET), [MySQL point in time](https://dev.mysql.com/doc/refman/8.4/en/point-in-time-recovery-binlog.html), [positions](https://dev.mysql.com/doc/refman/8.4/en/point-in-time-recovery-positions.html), [SQL Server point in time](https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/restore-a-sql-server-database-to-a-point-in-time-full-recovery-model), [tail-log backup](https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/tail-log-backups-sql-server), [mongorestore](https://www.mongodb.com/docs/database-tools/mongorestore/), [Elasticsearch restore](https://www.elastic.co/docs/deploy-manage/tools/snapshot-and-restore/restore-snapshot), [Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIT.html), [Azure SQL backups](https://learn.microsoft.com/en-us/azure/azure-sql/database/automated-backups-overview).

The part about Google Cloud SQL was not checked for this version. Read its page first.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
