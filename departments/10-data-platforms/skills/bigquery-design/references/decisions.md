# Decisions in BigQuery design

Limits were read in the official pages on the date at the end. Look again before you build a design close to a limit.

## Partition, cluster, or both?

| | Partition | Cluster |
|---|---|---|
| Columns | One, at the top level: date, timestamp, datetime or integer | Up to four, at the top level, not repeated |
| Cost known before the run | Yes, in the dry run | No, only an upper limit |
| Good for | Expiration, replacing a day, hard cost limits | Many different values, several filters |
| Pays off from | About 10 GB in one partition on average | About 64 MB in a table or partition |
| Price | More metadata. Limits on count and changes | None. Sorting again in the background is free |
| Can be added later | No, you create a new table | Yes, but old data stays unsorted until it is rewritten |

**Both** is the normal answer for large event tables. **Only cluster** is the normal answer for everything below some hundred GB.

### Which size of partition?

| Situation | Choose |
|---|---|
| Much data for each day, years of history | Day |
| Very much data, less than about six months kept | Hour. Count: 6 months is about 4,400 partitions |
| Little data for each day, or changes spread over more than 500 dates | Month or year, **and** cluster by the same date column |
| Changes touch most partitions every few minutes | No partitions, only clusters |
| No useful date, but ranges of an ID | Integer range. Values outside go to `__UNPARTITIONED__` |

### Which cluster order?

Do not guess. Calculate for each order: runs a day x GB read, summed over the real questions. Equality filters that are used most often usually come first. If two questions need opposite orders, ask first if one of them can read a small prepared table instead. That is often much cheaper than any order. The [example](example.md) shows it.

## One table or several?

| Nest the child rows | Keep a separate table |
|---|---|
| Always read with the parent | Read alone, or joined to many things |
| Written once, together | Changes on its own, or arrives much later |
| Dozens for each parent | Could grow without limit. A row has a maximum of about 100 MB |
| `UNNEST` is fine for your users | Users only have a tool that cannot unnest |

A filter on a nested field cannot use clusters or partitions. Copy the field you filter on to the top level. `SELECT DISTINCT`, `INTERSECT` and `EXCEPT DISTINCT` do not work with records.

## View, materialized view or table?

| Need | Choose | Watch out |
|---|---|---|
| Rename, join, hide columns | View | It saves nothing. Each query reads the base |
| The same sums, many times a day, base mostly appended | Materialized view, incremental | Few SQL features: no window functions, no `CURRENT_DATE()`, no math on top of sums |
| Complex SQL, some delay is fine | Scheduled query into a table, or a non-incremental materialized view with `max_staleness` | Each refresh runs the whole query |
| Changed or deleted rows in the base | Partition the materialized view like the base | Otherwise one delete makes the whole view useless until the next refresh |

Keep ratios out of the materialized view. Store `sum` and `count` there, and divide in a normal view on top. Creating materialized views is not possible in the Standard edition.

## How should data arrive?

| Need | Choose | Repeat-safe? |
|---|---|---|
| Hourly or daily files | Load job. Many files in one job | Yes, if it replaces one partition |
| Seconds, and a few duplicates are fine | Storage Write API, **default stream** | No: at least once |
| Seconds, and every row exactly once | Storage Write API, own stream in committed type, with offsets | Yes, if you keep the offsets. `ALREADY_EXISTS` means: fine, go on |
| A batch that appears all at once | Storage Write API, pending type | Yes, until the commit |
| Changes from a source database | Change data capture with a primary key and `max_staleness` | Yes, by key |
| Old code with `insertAll` | It still works, under the name Storage Write API (REST) | Only for about a minute, best effort. It costs more |

**Change data capture trap:** without `max_staleness`, each query merges fresh changes itself. Then partition pruning is switched off, and the query reads the whole table.

## Where should the data live?

| Kind | Choose it when | Price you pay |
|---|---|---|
| Native table | Default | Other engines read it through an API |
| Iceberg managed table | BigQuery writes, and other engines must read the same files in your bucket | Nobody else may write or delete there. Foreign files are **deleted** by the cleanup, and two tables on one path destroy each other |
| BigLake table over files | Files belong to another process, and users must not get rights on the bucket | Slower, no clustering |
| Plain external table | One-time look at files | Users also need rights on the files. A dry run may show 0 bytes, but you pay |

If another catalog outside BigQuery owns the Iceberg tables, do not use the managed kind. See `lakehouse-tables` for the format itself.

## Checked

Checked on 2026-12-31: [partitions](https://docs.cloud.google.com/bigquery/docs/partitioned-tables), [pruning](https://docs.cloud.google.com/bigquery/docs/querying-partitioned-tables), [clusters](https://docs.cloud.google.com/bigquery/docs/clustered-tables), [nested data](https://docs.cloud.google.com/bigquery/docs/nested-repeated), [keys](https://docs.cloud.google.com/bigquery/docs/primary-foreign-keys), [materialized views](https://docs.cloud.google.com/bigquery/docs/materialized-views-intro), [their SQL](https://docs.cloud.google.com/bigquery/docs/materialized-views-create), [Storage Write API](https://docs.cloud.google.com/bigquery/docs/write-api), [change data capture](https://docs.cloud.google.com/bigquery/docs/change-data-capture), [external tables](https://docs.cloud.google.com/bigquery/docs/external-tables), [BigLake](https://docs.cloud.google.com/bigquery/docs/biglake-intro), [Iceberg managed tables](https://docs.cloud.google.com/bigquery/docs/biglake-iceberg-tables-in-bigquery), [datasets](https://docs.cloud.google.com/bigquery/docs/datasets-intro), [editions](https://docs.cloud.google.com/bigquery/docs/editions-intro), [limits](https://docs.cloud.google.com/bigquery/quotas).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
