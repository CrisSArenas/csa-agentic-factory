---
name: databricks-lakehouse
description: "Designs and builds lakehouse tables on Databricks: catalogs and schemas, bronze, silver and gold layers, liquid clustering, Auto Loader ingestion, streaming tables, materialized views and Lakeflow pipelines. Use when someone plans a new lakehouse or medallion architecture, asks how to lay out, partition or cluster a Delta table, loads files or database changes into Databricks, sees UnknownFieldException or too many small files, or must choose between a streaming table and a materialized view."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Databricks lakehouse

Most lakehouse problems are decided on the first day: nobody wrote down what one row is, a table got partitions it did not need, or a layer was added because a diagram had three boxes. Settle those points first. The platform now does most of the tuning by itself.

## When to use

- A new domain, table or pipeline on Databricks
- A table is slow, or has too many small files
- Files or database changes must arrive in Databricks
- Not for running and scheduling it. Use `databricks-jobs`
- Not for who may see what. Use `databricks-governance`
- Not for Delta or Iceberg across several engines. Use `lakehouse-tables`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `DESCRIBE DETAIL`, `DESCRIBE HISTORY`, `DESCRIBE EXTENDED`, `SHOW`, queries on system tables, a pipeline dry run | `DROP`, `CREATE OR REPLACE`, `RESTORE`, `OPTIMIZE ... FULL` on a large table |
| Building in a development catalog | A **full refresh** of a streaming table: it empties the table and reads the source again |
| | New clustering keys, retention or table features on a shared table |

A full refresh can only bring back what the source still has. With a Kafka topic that keeps one day, the rest is gone.

## Steps

### 1. Write the contract before the table

One line for each table: **one row is one what**, the key, how fresh it must be, who owns it, who reads it. If two people give different answers for "one row", stop here. No layout repairs that. For the model itself use `data-model`.

### 2. Look at the real size

```sql
DESCRIBE DETAIL cat.sch.tab;   -- numFiles, sizeInBytes, clusteringColumns, partitionColumns
```

Divide size by files. Run `scripts/table_health.sql` to see this for all managed tables. Most tables are far too small to need any special layout.

### 3. Place it: catalog, schema, table

- **Catalog** = the line you isolate by: usually environment plus domain, such as `sales_prod`. It is open to every workspace on the same metastore until you bind it.
- **Schema** = a layer or a team. Grants work well here.
- **Table** = managed. External only when a tool outside Databricks must reach the files and cannot use the open APIs.
- Files that are not tables go into a **volume**, never into the DBFS root.

See [decisions](references/decisions.md).

### 4. Decide the layers, one by one

Each layer must earn its place. Ask what breaks without it:

| Layer | It is there because | Leave it out when |
|---|---|---|
| Bronze: as it arrived, only added to | You can rebuild everything after a mistake, and prove what was sent | The source is itself a governed table that keeps its history |
| Silver: one clean row for each thing | Several users need the same cleaning | Never silently. Two reports that clean differently will disagree |
| Gold: shaped for one question | It is asked often, or the rule is easy to get wrong | One view is fast enough |

Do not write from ingestion straight into silver. A broken record or a new column would then stop the table that people use.

### 5. Choose the layout

1. New table: `CLUSTER BY AUTO` when predictive optimization is on, otherwise `CLUSTER BY` one or two columns that people really filter on.
2. Under 1 TB: no partitions. Up to 100 TB: still clustering.
3. Keys changed on an existing table? Old data stays as it was until `OPTIMIZE ... FULL`.

### 6. Choose how data comes in

| Source | Use |
|---|---|
| Files in storage | Auto Loader |
| Changes from a database | `AUTO CDC`, with a column that gives the order |
| Full copies only | `AUTO CDC FROM SNAPSHOT` |
| A business app with a managed connector | Lakeflow Connect |

Start triggered, not continuous. Triggered fits every 10 minutes, every hour or every day.

### 7. Make bad rows visible

For each rule choose: keep and count, drop and count, or stop. If you drop, write the rows to a side table too. A count alone cannot tell anyone **which** orders are missing.

### 8. Prove it

- Count and sum match the source, for the same moment.
- A second run with the same input changes nothing.
- The side table plus the good rows equal the input.
- The three most common queries read only part of the files: look at files pruned in the query profile.

The [example](references/example.md) shows all four with numbers.

## Done when

- Every table has its contract in the table comment, and a group as owner
- The second run was done, with numbers
- Each layer and each clustering key has a reason in one line
- Someone knows which tables must never get a full refresh, and the setting is on
- You wrote down what was not tested, such as late data or a changed schema

## Common mistakes

- Partitioning by customer or by day "for speed". It makes thousands of tiny files.
- Reading `_rescued_data` never. New and broken fields sit there for months.
- Joining a dimension inside a streaming table. Old rows keep the old value when the dimension changes. Use a materialized view for that.
- Putting the checkpoint into a bucket with a lifecycle rule. When the rule cleans up, the stream has lost its memory.
- Three layers of copies with no change between them. That is three times the cost and no gain.
- Scheduling `OPTIMIZE` while predictive optimization does the same work.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You choose catalogs, table types, keys, tables or views, ingestion |
| [references/failures.md](references/failures.md) | Something is slow, missing, doubled or stopped |
| [references/example.md](references/example.md) | You want to see a design from question to proof |
| `scripts/table_health.sql` | You want the tables that need attention. Read-only |

Databricks publishes its own agent skills and MCP servers. Use them for live access when they are installed.

Not connected to or approved by Databricks.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
