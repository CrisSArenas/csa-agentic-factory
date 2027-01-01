# Decisions for a lakehouse on Databricks

Limits and versions change. Look at the linked page before you put a number into a contract.

## How to cut catalogs and schemas

| Situation | Choose | Price |
|---|---|---|
| One company, few teams | One catalog for each environment: `dev`, `test`, `prod`. Schemas for the domains | A domain cannot have its own storage or owner at the top level |
| Several domains with their own owners | One catalog for each domain and environment: `sales_prod` | More names, more grants to keep equal |
| Data that must never leave one workspace | Its own catalog, **bound** to that workspace | People elsewhere cannot use it, even with a grant |
| A layer for each catalog (`bronze`, `silver`) | Only if the layers have different owners | Every domain is now spread over three catalogs |

Three rules:

1. Set the managed storage on the **catalog**. Then storage follows the same line as access.
2. Do not put the environment into the table name. Pass the catalog as a parameter.
3. A name is hard to change: lineage is not kept when a catalog, schema or table is renamed.

## Managed or external?

```
Must a tool outside Databricks read or write the files directly?
|-- no  -> managed
`-- yes -> Can it use the Unity REST API or the Iceberg REST catalog?
           |-- yes -> managed, with EXTERNAL USE SCHEMA for that one identity
           `-- no  -> Is read-only by path enough?
                      |-- yes -> managed, with Compatibility Mode (a read-only copy)
                      `-- no  -> external. You now own layout, cleanup and deletion
```

What you lose with external: predictive optimization, automatic clustering, and automatic deletion of files after `DROP`. Good to know for managed tables: a dropped table can be brought back with `UNDROP` for 7 days by default.

## Clustering keys

| Question | Answer |
|---|---|
| Who chooses? | `CLUSTER BY AUTO` looks at the real queries. It needs a managed table and predictive optimization |
| How many? | Up to four. Under 10 TB, more keys can make a filter on one column slower. Start with one or two |
| Which? | Columns in `WHERE` and in joins, not columns in `SELECT` |
| Two that move together, such as date and month? | Only one of them |
| Which columns are allowed? | They need statistics. By default these exist for the first 32 columns. Put the keys at the front of a wide table |
| Small loads? | Clustering during the write starts only above a size: about 1 GB in one transaction for a managed table under 640 GB. Smaller loads are clustered later by `OPTIMIZE` |

**When `AUTO` picks nothing**, that is often the right answer: the table is small, rarely read, or already in a good order. Look at the reason in the History tab before you force keys.

**From partitions to clustering:** on Databricks Runtime 18.1 and above, `ALTER TABLE ... REPLACE PARTITIONED BY WITH CLUSTER BY (...)` converts a Delta table. On older versions, copy it into a new table and switch a view.

**The one honest case for partitions** is above 100 TB, after you have tested clustering. Each partition should then hold at least 1 GB.

## Streaming table, materialized view or view?

| | Streaming table | Materialized view | View |
|---|---|---|---|
| Reads each input row | Once | As often as needed to be correct | On each query |
| Right after a late change in a joined table | No, old rows stay | Yes, after the next refresh | Yes |
| Good for | Ingestion, very large data that is only added to | Joins, totals, gold | Light renames and filters |
| You change the query | Only new rows follow the new rule | Everything follows | Everything follows |
| Danger | A full refresh when the source has forgotten | Cost, when it cannot be refreshed in parts | Slow when stacked five deep |

A rule of thumb: **streaming tables up to silver, materialized views after the first join**.

## Auto Loader: what happens with a new column?

| Mode | A new column arrives | Choose it when |
|---|---|---|
| `addNewColumns` (default without a schema) | The stream stops once, remembers the column, and goes on after a restart | The job restarts by itself, and new columns are welcome |
| `rescue` | Goes on. The value lands in `_rescued_data` | It may never stop, and someone reads that column |
| `failOnNewColumns` | Stops until a person changes the schema | The format is a contract |
| `none` (default **with** a schema) | Ignored, and lost without a rescue column | Almost never |

For JSON and CSV all columns arrive as text by default. That is good for bronze: nothing is lost. Give the types in silver.

Auto Loader does not promise the **order** of files. Order must come from a column in the data.

## Warn, drop or stop?

| The rule protects | Action |
|---|---|
| Something worth knowing, such as a missing phone number | Keep and count (`EXPECT`, the default) |
| The meaning of the table, such as a missing key | Drop **and** write to a side table |
| Money, law or safety | Stop the update (`ON VIOLATION FAIL UPDATE`). Agree first who gets up at night |

Expectations see one row at a time. They cannot find duplicates or a missing day. For that, add a check that compares totals, see `data-quality`.

## Triggered or continuous?

Count the hours. Example: a run of 4 minutes every hour is 96 minutes of compute a day. Continuous is 1,440 minutes. So continuous must be worth about 15 times the running time. If it is, run the pipeline from a continuous **job**, not with the built-in continuous setting. Databricks recommends the job.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
