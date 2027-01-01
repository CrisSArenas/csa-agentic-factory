---
name: postgres-operations
description: "Keeps a PostgreSQL server healthy: connections and pooling, locks, vacuum and wraparound, replication and slots, WAL and disk, safe schema changes and version upgrades. Use when Postgres shows 'too many clients already', 'remaining connection slots are reserved', 'must be vacuumed within', 'canceling statement due to lock timeout' or 'conflict with recovery', when pg_wal fills the disk, a migration blocks the app, a replica lags, autovacuum never ends, or a major upgrade is planned."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# PostgreSQL operations

Most Postgres incidents have the same root: something old that nobody closed. An open transaction, a forgotten replication slot, a prepared transaction. It blocks a lock, keeps dead rows or fills the disk. So look for the oldest thing first, and for the setting last.

## When to use

- The server refuses connections, hangs, or its disk fills
- A migration must run on a table that is in use
- Vacuum, replication, slots or an upgrade need a decision
- Not for one slow query. Use `postgres-tuning`
- Not for restoring data. Stop writing to the damaged server, and use `database-recovery`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| All files in `scripts/`. They only read | `pg_cancel_backend`, and above all `pg_terminate_backend` |
| `EXPLAIN` without `ANALYZE` | Any DDL, `REINDEX`, `REPACK`, `VACUUM FULL`, `CLUSTER` |
| Reading settings and logs | Changing settings, dropping a slot, failover, restart, upgrade |

Three things cannot be undone: dropping a slot that a consumer still needs, deleting files in `pg_wal` by hand, and promoting a standby while the old primary still takes writes. **Never delete files in `pg_wal`.** The server may not start again.

Use a role with `pg_monitor`, not a superuser. Let the session protect itself:

```
PGOPTIONS='-c default_transaction_read_only=on -c statement_timeout=30s' \
  psql "service=prod" -X -f scripts/1_overview.sql
```

## Steps

### 1. Know where you are

Run `scripts/1_overview.sql`. Write down the version, whether this is the primary or a standby, and who runs it: your team, or a cloud service. On a managed service, superuser, files and some settings are not yours, and failover has its own procedure.

Result: one line with version, role, size, and the age of the oldest transaction ID.

### 2. Is somebody hurt right now?

Choose by the sign:

| Sign | Go to |
|---|---|
| Everything hangs, but the processor is calm | `scripts/2_who_blocks.sql`, then [failures](references/failures.md), part A |
| `too many clients already` | Part B. Do not raise `max_connections` first |
| Disk nearly full | `scripts/4_replication_and_wal.sql`, then part C |
| Warning about wraparound | `scripts/3_vacuum_health.sql`, then part D. Do this today |
| Standby late, or its queries are canceled | Part E |

Save the output before you end a session. Afterwards the evidence is gone.

### 3. Find the oldest thing

`3_vacuum_health.sql`, part A, lists everything that stops cleanup: sessions, prepared transactions, slots, and feedback from standbys. **If one of them is old, no vacuum setting will help.** Vacuum runs, finds the dead rows, and may not remove them. In the vacuum log you read `are dead but not yet removable`.

Result: the name of the holder and its owner, or the sentence "nothing old is open".

### 4. Give vacuum what it needs

Only when step 3 is clean:

- A large table changes all the time: lower `autovacuum_vacuum_scale_factor` **for this table**. 20% of 500 million rows is 100 million dead rows before vacuum starts.
- All workers are always busy: first let each one work faster (cost limit), then add workers. More workers share the same limit, so more workers alone change little.
- Never turn autovacuum off for a table "for the load". People forget to turn it on again.

Compare `last_autovacuum` and dead rows a day later.

### 5. Change tables without stopping the app

Read the table "What locks what" in [decisions](references/decisions.md) before any DDL. The rule behind it:

> A DDL statement that waits for its lock makes **every later query on that table wait behind it**. So the danger is not the length of the change. It is the wait before it.

```sql
set lock_timeout = '3s';          -- give up instead of blocking everybody
alter table orders add column note text;
```

If it fails with `canceling statement due to lock timeout`, nothing happened. Wait a little and try again, a limited number of times. Use `CREATE INDEX CONCURRENTLY`, and check afterwards that the index is valid. The order of a full change (add, write both, copy, switch, remove) is in `schema-change`, and the copying in `backfill`.

### 6. Check replication and the way back

- Every slot has an owner, and `max_slot_wal_keep_size` has a limit. The default has none.
- The archive does not fail (`fails_now`), and its last success is minutes old.
- Somebody restored a backup lately, on another machine, and knows how long it took. If not, hand it to `database-recovery` and say so in the report. A standby is **not** a backup: it copies a `DROP TABLE` within a second.

### 7. Upgrade in two separate ways

- **Minor** (19.0 to 19.1): new program files and a restart. Do it within weeks. The project itself calls it less risky than staying on the old one.
- **Major** (17 to 19): choose between `pg_upgrade` and logical replication in [decisions](references/decisions.md). Practice on a restored copy, and measure the time.

### 8. Leave alarms, not memories

Alert on: age of the oldest transaction, idle in transaction longer than 5 minutes, WAL kept by slots, archive failures, transaction ID age above your normal peak, connections above 80% of the limit, and days until the disk is full. The limits are rules of thumb. Set them from your own normal week.

## Done when

- The cause is one sentence with the output that proves it
- The sign is gone for longer than it took to appear before
- Every change has its old value written next to it
- Slots, prepared transactions and idle transactions have an owner or are gone
- It is clear when the last restore test was, even if the answer is "never"

## Common mistakes

- Ending the **waiting** session instead of the root blocker. The next one waits a second later.
- Raising `max_connections` to 2,000. Use a pool. More active sessions than processors make each one slower.
- `VACUUM FULL` at noon. It locks out readers and writers until it ends, and needs room for a second copy.
- Running DDL without `lock_timeout` "because it takes only a millisecond".
- Forgetting the invalid index after a failed `CONCURRENTLY`. It costs every write and helps no read.
- Raising `autovacuum_freeze_max_age` to silence a warning.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | You have a sign or a message, and want cause, proof and repair |
| [references/decisions.md](references/decisions.md) | You must choose a lock-safe way, a pool mode, a slot limit or an upgrade path |
| [references/example.md](references/example.md) | You want to see a full case: the disk fills at night |
| `scripts/1_overview.sql` to `4_replication_and_wal.sql` | You need facts. They only read, on versions 15 to 19 |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
