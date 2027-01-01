---
name: schema-change
description: "Changes tables that are in use, without downtime: finds every reader, adds first, writes both, fills old rows, moves readers, removes last, with lock checks, a tried way back and proof that nobody uses the old thing. Use before any migration on a live database or warehouse table, for renames, type changes, new required columns, indexes on large tables, splitting or dropping tables, or when a migration has blocked production."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Schema change

Code can be rolled back within a minute. Data cannot. And during each release, old and new programs run side by side for some minutes, both on the same table. From these two things follows everything: **first add, last remove, and between them both ways work.** One large step becomes five boring ones, and each one can be taken back.

## When to use

- Each migration of a table that is in use
- Rename, other type, new required column
- Index on a large table
- Split, join, delete
- A migration has blocked everything

Designing tables: `data-model`. Filling old rows: `backfill`. Databases in depth: `postgres-operations`, `mysql-operations`, `sqlserver-operations`.

## Safety first

| Free to do | Needs a yes, each time |
|---|---|
| Searching readers, trying on a copy | Each change in production |
| | Deleting: column, table, index, rows |

Before deleting: a backup, whose restoring **was tried**.

## Steps

### 1. Who reads and writes?

Code in **all** repositories, jobs, reports, exports, other teams, triggers, views, a person with a tool. Search for the name, and also ask the log of the database. [Finding readers](references/readers.md).

### 2. How large, how busy?

Rows, size, writes per second. 10,000 rows: most things are fine. 50 million: each word counts.

### 3. Break it into phases

| Phase | | Can go back? |
|---|---|---|
| 1 Add | New column or table, empty allowed | Yes |
| 2 Write both | Program writes old and new | Yes |
| 3 Fill | Old rows in portions | Yes |
| 4 Compare | Old = new, for days | Yes |
| 5 Read new | One reader after the other | Yes |
| 6 Stop the old one | Program no longer writes it | Barely |
| 7 Remove | After a whole cycle of the business | **No** |

Each one its own release. Small things need fewer of them. A **rename** needs all.

### 4. What does it lock?

Look up for your database and version: [locks](references/locks.md). With a short limit for waiting, so that a queue does not build up behind it.

### 5. Try it on a copy

Same size, with load beside it. Time it. Also the way back.

### 6. The program first, or the table?

Adding: table first, then the program. Removing: program first, then the table. Otherwise somebody stands there without a column.

### 7. Run it

Quiet hour, somebody watches: locks, response times, errors. Written down: when do we stop?

### 8. Is it really not used?

Before removing: log, numbers, and then **rename or block** instead of deleting. If after two weeks nobody has shouted: delete.

### 9. Clean up

Double writing, switch, old code, documentation.

## Done when

- Each phase was released alone, and the way back was tried
- No lock longer than about a second on a live table
- Old and new were equal, with a number
- The old thing is gone, with proof that nobody read it

## Common mistakes

- Table and program in one release, with a rename.
- Tried with 100 rows.
- `NOT NULL` at once, and the old program cannot write anymore.
- "I have searched, nobody uses it", in one repository.
- Three phases done, and the fourth forgotten for two years.

## Files

| Open | When |
|---|---|
| [references/locks.md](references/locks.md) | What blocks, and the gentle way |
| [references/readers.md](references/readers.md) | Who uses this column? |
| [references/failures.md](references/failures.md) | It hangs, it was wrong, back |
| [references/example.md](references/example.md) | One address becomes several |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
