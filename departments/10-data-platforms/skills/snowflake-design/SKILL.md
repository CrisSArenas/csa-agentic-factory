---
name: snowflake-design
description: "Designs databases, schemas, tables and the layers between them on Snowflake, and reviews designs that exist. Use when someone asks how to structure Snowflake, which table type to take, dynamic table or stream and task or view, whether a clustering key helps, Iceberg or native tables, how to separate dev and prod, how to build a semantic view, or why a table has duplicates although it has a primary key."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Snowflake design

Snowflake forgives a lot, so bad designs live for years. The expensive mistakes are not about speed. They are a table where nobody knows what one row is, five copies of the same logic, and environments that share one set of rights. Settle those first. Layout and clustering come last, and often not at all.

## When to use

- A new database, data product or reporting area on Snowflake
- A choice: table type, dynamic table or task, native or Iceberg, clone or separate account
- A table is slow or wrong, and the query itself looks fine
- Not for loading and scheduling. Use `snowflake-pipelines`
- Not for roles, masking and sharing. Use `snowflake-governance`
- Not for a high bill. Use `snowflake-cost`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `show`, `describe`, `get_ddl`, `explain`, queries on a small warehouse | `create or replace` on anything that exists: history, streams and grants can be lost |
| New objects in a development database | `alter table ... cluster by`: it starts a cost that continues |
| `system$clustering_information` | Lower retention, or a switch to transient |
| `scripts/1_tables.sql` | `drop`, `undrop`, `swap`, and any change in production |

## Steps

### 1. Write the contract before the first table

For each table that people will read, five lines:

```
One row is:   one order line, after returns are applied
Key:          order_id + line_no
Fresh:        60 minutes at most, 7:00 to 20:00
Readers:      finance dashboard, 40 analysts, one export
Owner:        role SALES_DATA_OWNER, contact: a team, not a person
```

If two people give different answers to "one row is", stop. No feature repairs that.

### 2. Look at what is there

Run `scripts/1_tables.sql`. It lists tables by size with type, retention, clustering key and owner. Look for four things: tables owned by `ACCOUNTADMIN`, large tables that are rebuilt daily but keep long retention, clustering keys on small tables, and the same name in several schemas.

### 3. Draw the containers

- One **database** for each environment and data domain, such as `PROD_SALES`. Rights, clones and retention are all easy to set at this level.
- One **schema** for each layer: raw, cleaned, published. Readers get only the published one.
- Publish through views or dynamic tables with listed columns, so that you can change what is behind them.
- Use managed access schemas, so that grants are decided in one place.

Details and exceptions are in [decisions](references/decisions.md).

### 4. Choose how each table is built

```
Is it only renaming and filtering?               -> view
Can it be one SELECT, and is a minute old fine?  -> dynamic table
One MERGE or INSERT, rows must be kept as is?    -> dynamic table with custom refresh
Several statements, a procedure, outside calls?  -> stream and task
One table, always current, same query all day?   -> materialized view
```

For dynamic tables, write the refresh mode down. `AUTO` decides once, when the table is created, and it can choose `FULL` without an error.

### 5. Choose the table type

Permanent for what you cannot rebuild. Transient for what you can, because there is no fail-safe and you cannot change the type later. Iceberg when another engine must read or write the same files. Hybrid only for many small reads and writes by key.

### 6. Prove the key

Primary keys on standard tables are information. Snowflake does not check them. So each build ends with a test:

```sql
select order_id, line_no, count(*) as copies
from prod_sales.published.order_lines
group by order_id, line_no
having count(*) > 1;
```

This matters twice when you add `rely`, because dynamic tables then trust the key to find changed rows.

### 7. Think about clustering last

All of these must be true: the table has very many micro-partitions (usually terabytes), important queries read a small part of it, most of them filter on the same one to three columns, and the query profile shows that scanning is the slow step. Otherwise leave it alone. If yes, test on a copy, and compare partitions scanned before and after.

### 8. Separate the environments

Clone for tests, and know what a clone brings along: grants on the objects inside, suspended tasks, paused pipes, and real personal data. Read the clone section in [failures](references/failures.md) before you clone production.

### 9. Describe it once

If dashboards and AI agents answer the same question differently, put the definitions in a semantic view: tables, relationships, metrics, and a clear description for each. Start with 5 to 10 tables of one business area.

### 10. Prove the design

Load real data twice, and compare counts, sums and keys. Run the five most important questions of the readers. Read as the reader role, not as the owner.

## Done when

- Each published table has a contract, and its key test returns no rows
- `show dynamic tables` shows the refresh mode that you wrote down
- A reader role can read the published schema, and is refused in raw
- Each clustering key has a measurement that justifies it
- The DDL is in git, and a second run of it changes nothing

## Common mistakes

- Clustering to repair a slow join. Clustering helps to skip data, and nothing else.
- `create or replace table` in every run. It cuts the history, makes streams stale, and forces dynamic tables to start again.
- A timestamp stored as text, because "the source sends it that way".
- `select *` in a published view.
- Leaving the last table of a chain on `TARGET_LAG = DOWNSTREAM`. It never refreshes, and nobody is told.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You must choose a container, table type, build method, refresh mode, clustering key or Iceberg storage |
| [references/failures.md](references/failures.md) | Something is slow, wrong, stale or rebuilt without a reason you know |
| [references/example.md](references/example.md) | You want to see a design with a wrong idea that was given up |
| `scripts/1_tables.sql` | Step 2. Read-only. It needs a Snowflake account |

Not connected to or approved by Snowflake.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
