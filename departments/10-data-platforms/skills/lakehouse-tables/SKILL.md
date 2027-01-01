---
name: lakehouse-tables
description: "Designs and repairs Delta Lake and Apache Iceberg tables so that every engine reads them quickly and safely: file sizes, layout, compaction, retention, schema changes and the choice of format. Use when tables in object storage are slow, full of small files, cannot be read by another engine, fail with concurrent write conflicts, cost too much storage, or when someone asks Delta or Iceberg."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Lakehouse tables

A lakehouse table is a folder of files, and a list that says which of them count today. Almost everything that goes wrong is one of two things: the files have the wrong size or order, or somebody touched the files without the list.

## When to use

- The choice between Delta and Iceberg, or a table that several engines share
- Queries on object storage are slow, or planning alone takes minutes
- Storage grows much faster than the data
- Write conflicts, or a reader that says "unsupported"
- On one platform only, its own kit is more exact: `databricks-lakehouse`, `snowflake-design`, `bigquery-design`, `fabric-lakehouse`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| History, snapshots, number and size of files, a dry run | Compaction on a large table: it costs money, and can disturb writers |
| Reading with time travel | `VACUUM`, expiring snapshots, deleting orphan files: **they delete for good** |
| | A new table version or feature: old readers stop, and mostly there is no way back |

**Never delete, move or copy single files in the folder of a table.** The list still points to them. To move a table, use its own commands.

## Steps

### 1. Who reads and who writes?

Make a list: engine, version, reading or writing, how often. This list decides the format, the features and the time for care. Only **one** engine should write to a table, if you can arrange it.

### 2. Choose the format

If your main platform has a clear favorite, take it. Otherwise, read [decisions](references/decisions.md). Both are good. Switching later is work, but it is possible, and a layer between them lets others read.

### 3. Who keeps the list?

The **catalog** is more important than the format. It says where the table is, who may read it, and it makes sure that two writers do not overwrite each other. Choose one catalog for production. A table that is found only by its path has no rights and no protection.

### 4. Choose the layout for the questions

- Which column is in the filter of most queries? Usually a date, and then one id.
- Small table, below about 1 TB: no partitions. Let the files be sorted or clustered.
- Delta: liquid clustering. Iceberg: hidden partitions with a transform, such as `days(created_at)`, and a sort order.
- Never partition by something with many values, such as a customer id.

### 5. Keep the files at a good size

Target: 128 MB to 1 GB for large tables. Iceberg aims at 512 MB by default. 10,000 files of 1 MB are slow. 20 of 500 MB are quick.

Small files come from streaming, from many parallel writers and from updates. So plan the **care** on the first day: compaction each day for busy tables, and each week for quiet ones. Is there automatic care on your platform? Then switch it on, and check that it really runs.

### 6. Decide how long the past stays

| You need it for | Keep |
|---|---|
| "Oops, go back" | 7 days |
| A slow reader or a stream that stood still | Longer than its longest pause |
| Checks by an auditor | Not here. Make a copy on purpose |

Deleting old versions has two steps, and both are necessary: first they leave the list, and then the files are removed. In Delta, `VACUUM` does not run by itself in the open-source version. In Iceberg, expire the snapshots, and then remove orphan files, older than 3 days.

### 7. Plan changes of the schema

Add columns, widen types, rename through the table command: fine in both formats. Narrowing a type, or using a column for something else, is a new column. Iceberg finds columns by an id, and not by their name. In Delta, renaming needs column mapping, and that raises the version that readers need.

### 8. Test with every engine

Write with one, read with **each** other: rows, sums, the largest and smallest date, empty values, decimal numbers, time zones. Then delete some rows, and read again. Deleted rows that still appear in one engine are the classic trap.

## Done when

- Each engine from step 1 gives the same counts and sums, also after an update and a delete
- The average file is in the target range, and care runs on a schedule with an alert
- The retention is written down, and one restore to yesterday was tried
- The list of features of the table fits all readers

## Common mistakes

- Two engines write to the same table through two different catalogs. Changes of one disappear.
- Turning on a new feature because it is new. Tomorrow the report cannot read the table.
- A vacuum with zero hours to save storage. Running queries fail, and time travel is gone.
- Partitions by day for a table with 5 MB a day.
- Believing that deleted personal data is gone. It still lives in old versions until they are removed.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Delta or Iceberg, layout, update method, retention, sharing |
| [references/failures.md](references/failures.md) | You have a sign or an error message |
| [references/example.md](references/example.md) | You want to see a slow table repaired |

Not connected to or approved by the Delta Lake or Apache Iceberg projects.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
