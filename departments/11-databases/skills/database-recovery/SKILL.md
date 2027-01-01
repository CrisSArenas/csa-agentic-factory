---
name: database-recovery
description: "Gets a database back after deleted data, a wrong update, corruption, a lost server or ransomware, and prepares and tests the restore before it is needed. Use at once when someone ran DROP TABLE or DELETE without WHERE, when data is corrupt or a server is gone, or when you plan RPO, RTO, backups, point-in-time recovery or a restore drill for any database."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Database recovery

In the first ten minutes after a data loss, people destroy more than the accident did: they restart, they restore **over** the only good copy, they let the old logs be deleted. So the order is always the same: stop the damage, save what is there, restore **beside** it, compare, and only then put it back.

## When to use

- **Now:** data was deleted or overwritten, a database does not start, pages are damaged, a server is gone, files were encrypted by an attacker
- **Before:** you want to know if you could really restore, how long it takes, and how much would be lost
- Not for a slow or blocked database. Use the operations skill of the engine, such as `postgres-operations`
- For files, servers and whole sites, use `backup-and-restore` and `disaster-recovery`

## If it happened just now

1. **Write down the time.** When did it happen, to the second if possible? In which time zone? From logs, from the shell history, or from the person. Nobody will be punished for an honest time.
2. **Stop the writing** that makes it worse. Stop the job or the app part that does it, and not the whole database, if you can choose.
3. **Protect the past.** Stop every job that deletes old backups or logs. Raise the retention. Note which backup is the last good one.
4. **Is there a faster way than a restore?** See the table below.
5. **Save the present,** even if it is broken: a snapshot of the disk, or a copy of the files. For SQL Server, a tail-log backup.
6. **Call the owner.** They decide between "fast" and "complete".

Until now, you have changed nothing. Good.

| Is there ... | Then |
|---|---|
| An open transaction that did it, not yet committed | Roll it back. Finished |
| A **delayed** replica that has not arrived there yet | Stop applying at once. Take the data from there |
| Time travel or history (Snowflake, BigQuery, Delta, temporal tables, MariaDB system versioning) | Read the old state into a new table |
| A soft delete in the app | Undelete |
| The same data somewhere else: warehouse, search index, export, events | Perhaps enough for some tables. Check how old it is |
| A normal replica | No. It repeated the mistake within a second |

## Steps

### 1. Choose the moment

One moment **before** the mistake. A few seconds too late, and the mistake is in it again. If the time is not sure, find it in the log of changes. See [engines](references/engines.md).

### 2. Restore to a new place

Never over the damaged database. It is your second chance, and your proof. Check before: is there enough disk space, the same version, the same extensions, and the **key** for encrypted backups?

Keep the restored server away from everything: no mail, no jobs, no connection to payment systems. Otherwise, it starts its jobs with data from yesterday.

### 3. Check before you celebrate

- Does it start without errors? Run the check of the engine.
- Is the lost data there? Count, sums, newest row.
- Is the **mistake** not there?
- Compare five known records with something outside: an invoice, a mail, a screenshot.

### 4. Decide what goes back

| Situation | Choice |
|---|---|
| One table or some rows are lost, and the rest continued | Copy only these rows back. New data stays |
| Everything was wrong since that moment | Switch to the restored database, and enter the later changes again |
| Both have changes that are true | A careful merge, table by table, with the owner. Look at foreign keys and sequences |

The last case is the normal one. Write the rule for each table **before** you write the SQL.

### 5. Put it back

In one transaction, with a count before and after, and first on a copy. Save the rows that you replace. Then sequences, caches, search indexes and reports: they still show the old state.

### 6. Clean up, and learn

Make a fresh full backup. Put the retention back later. Keep the damaged copy for some weeks. Then use `learn`: why was it possible?

## For a day without an accident

1. Ask the owner for two numbers for each database. **RPO:** how much work may be lost? **RTO:** how long may it stand still? In minutes, with a price.
2. Look at what the current backups can really do. Often, the answer is "24 hours lost, and nobody knows how long".
3. Close the gap. See [decisions](references/decisions.md).
4. **Drill, every quarter.** Somebody who did not build it restores to a random moment, with the written guide only. Measure the time.
5. Alert when a backup is late, much smaller than usual, or was not tested for 90 days.

## Done when

- The data is back, and the owner has checked real records
- It is written down what is lost for good, and who is told
- A new backup exists and was read once
- There is one change that makes it harder to repeat

## Common mistakes

- Restoring over the original, and then finding out that the backup was from the wrong day.
- Running repair tools on the only copy. First copy, then try.
- Trusting "backup successful". It only says that a file was written.
- Backups in the same account as the database. An attacker or a wrong script deletes both.
- Forgetting the key, the users, the settings and the extensions.
- Promising a time to the management before the first restore test was finished.

## Files

| Open | When |
|---|---|
| [references/engines.md](references/engines.md) | You need the way for PostgreSQL, MySQL, SQL Server, MongoDB, Redis, Elasticsearch or a cloud service |
| [references/failures.md](references/failures.md) | The restore fails, or the data is damaged |
| [references/decisions.md](references/decisions.md) | You choose backups, retention and targets |
| [references/example.md](references/example.md) | You want to see a wrong `DELETE` from start to end |

Not connected to or approved by the makers of these databases.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
