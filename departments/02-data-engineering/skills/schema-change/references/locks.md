# What blocks

Checked on 2027-01-01. Look up your version: [PostgreSQL ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html), [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html), [MySQL online DDL](https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl-operations.html).

## The queue is the danger

A change that needs only 5 ms waits for a report that has been running for 10 minutes. And **all** new queries wait behind the change. So 5 ms become 10 minutes of standstill. Therefore always:

```sql
SET lock_timeout = '2s';
ALTER TABLE orders ADD COLUMN country TEXT;
```

Does not get it: gives up, nobody was hurt, try again in a minute.

## PostgreSQL

| Wish | Hard way | Gentle way |
|---|---|---|
| New column | With a changing default (`random()`, `clock_timestamp()`): writes the table anew | Without, or with a fixed default: immediate |
| Must not be empty | `SET NOT NULL` reads everything under a lock | `ADD CONSTRAINT c CHECK (x IS NOT NULL) NOT VALID`, then `VALIDATE CONSTRAINT c`, then `SET NOT NULL` (uses the check), drop the check |
| Index | `CREATE INDEX` blocks writing | `CREATE INDEX CONCURRENTLY`, not inside a transaction. Broken off? An invalid index remains: drop it, again |
| Foreign key | Reads both tables | `NOT VALID`, later `VALIDATE` |
| Other type | Mostly writes everything anew | New column, phases. Fine: `varchar(50)` to `varchar(100)` or `text` |
| Rename | Immediate, but breaks each reader | New beside old |
| Drop a column | Immediate | The danger is the reader, and not the lock |

## MySQL (InnoDB)

State what you expect, so that it refuses instead of copying silently:

```sql
ALTER TABLE orders ADD COLUMN country VARCHAR(2), ALGORITHM=INSTANT;
ALTER TABLE orders ADD INDEX idx_country (country), ALGORITHM=INPLACE, LOCK=NONE;
```

Large things: `gh-ost` or `pt-online-schema-change` build a copy beside it. Copies of the database run behind: watch the delay.

## SQL Server, Oracle

Online index needs the right edition. `sp_rename` breaks readers, also in views. See `sqlserver-operations`.

## Warehouses

Hardly locks, but: a new type often means writing everything anew, and that costs. Changing clustering moves data for days. Views with `SELECT *` do not see new columns, or break. See the skills of the platform.

## Look while it runs

```sql
SELECT pid, wait_event_type, state, now() - query_start AS since, left(query, 80)
FROM pg_stat_activity WHERE state <> 'idle' ORDER BY since DESC;
```

Before: does something run that is older than a minute? Then wait.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
