# Design decisions on Snowflake

Each part says what to choose, when, and what it costs.

## One account, or several?

| Choose | When | Price |
|---|---|---|
| One account, a database for each environment | Small and medium teams. Clones from production are wanted | One wrong grant reaches production. Account settings are shared |
| Separate accounts for production and the rest | Strict rules, or different people with admin rights | Roles, users and policies exist twice. Test data must be shared or replicated, and that is more work than a clone |

With one account, give each environment its own roles. Two databases with the same roles are not two environments.

## Schemas by layer

| Layer | Holds | Who reads | Table type |
|---|---|---|---|
| Raw | What the source sent, plus file name, row number and load time | Pipelines only | Permanent if the source cannot send it again. Otherwise transient |
| Cleaned | Types, names, one row per key | Data people | Dynamic tables, often transient |
| Published | What the contract promises | Everyone with a reader role | Views, or dynamic tables |

Skip the middle layer when it would only copy. Three layers are a habit, not a law.

## Table types

| Type | Time Travel | Fail-safe | Choose it when | Do not |
|---|---|---|---|---|
| Permanent | 0 to 90 days on Enterprise, 0 to 1 on Standard | 7 days | The data cannot be rebuilt | Use it for staging that is rewritten each day |
| Transient | 0 or 1 day | none | You can rebuild it, and somebody has tried | Expect to change it later. The type is fixed at creation |
| Temporary | 0 or 1 day | none | One session | Give it the name of a real table. It hides the real one in that session |
| Hybrid | see the docs | see the docs | Many small reads and writes by key. Keys are enforced | Use it for large scans or for dashboards |
| Iceberg | by snapshot and retention | only with Snowflake storage, for permanent tables | Other engines need the same files | Choose it "to be open" when nobody else reads it |

For dashboards with very many users, an interactive warehouse can read standard and dynamic tables. Its shortest auto-suspend is one hour, so it fits steady use only.

## Dynamic table, task, or view

| Need | Choose | Price |
|---|---|---|
| Joins and aggregates, a minute or more old is fine | Dynamic table | A change of the definition rebuilds it |
| Logic is one `MERGE` or `INSERT` | Dynamic table with `REFRESH USING` | You own the logic for updates and deletes |
| Procedures, several statements, outside calls, cron times | Stream and task | You write retries, order and alerts |
| One table, always current, the optimizer should use it alone | Materialized view | Enterprise edition. One table, no joins. Each change of the base costs upkeep |
| Cheap logic, or few readers | View | Every reader pays for the calculation |

**Target lag** is a promise about age, not a schedule. Put a time on the last table of a chain, and `DOWNSTREAM` on those before it. The shortest is 60 seconds. Ask what is really needed: 200 tables with one minute of lag mean 288,000 checks a day, even when no data changes.

## Refresh mode

| Mode | Choose it when |
|---|---|
| `ADAPTIVE` | The normal choice, if the query can be refreshed in parts. It rebuilds by itself when a large change makes that cheaper |
| `INCREMENTAL` | Small changes, mostly new rows, and a rebuild must never come as a surprise |
| `FULL` | The source is replaced completely each time, or the query needs all rows: `except`, `intersect`, exact percentiles |
| `AUTO` | Trying things out. Read `refresh_mode` and `refresh_mode_reason`, then write the mode into the code |

These do not work in parts: subqueries outside `FROM` (such as `where exists`), `limit`, sequences, `group by rollup`, outer joins without an equality. Usually a join or a second dynamic table solves it. Keep one grouping, `distinct` or window function in each table.

History that never changes can be frozen with `FROZEN WHERE (order_date < ...)`. Refreshes then skip it. Corrections in that part must be made by hand.

## Clustering

Ask in this order, and stop at the first "no":

1. Is scanning the slow step in the query profile?
2. Does the query read many more partitions than its filter needs?
3. Is the filter on the plain column, with the right type? If not, repair that first. It is free.
4. Is the table large, usually several terabytes?
5. Do most important queries filter on the same one to three columns?
6. Is it read much more often than it is changed?

Then choose the key: first the filter columns, then join columns, at most 3 or 4. Order them from few different values to many.

| Version | Who has it | Billing |
|---|---|---|
| Optima | Tables clustered for the first time since 1 September 2026, and every table with `CLUSTER BY AUTO` | A fixed rate for each uncompressed GB that arrives |
| Classic | Tables that were clustered before. They stay on it | The compute time of the work. Columns with very many values become expensive |

`CLUSTER BY AUTO` lets Snowflake choose and change the key. It is a good start if you have many tables and no time. It cannot replace an existing key directly: drop that one first. Under Optima, suspending is not a way to save, because you pay for the missed data when you resume.

## Iceberg

| Question | Choose |
|---|---|
| Does any other engine read or write these tables? | No: native tables. Yes: go on |
| Who changes them? | Mostly Snowflake: Snowflake as the catalog. Mostly others: an external catalog, with a catalog-linked database |
| Where do files live? | Snowflake storage for no upkeep and fail-safe. An external volume when the files must stay in your cloud account |

With an external volume, **you** own backup, file cleanup, and the bill for requests. With an external catalog there is no clustering and no care for small files by Snowflake. Keep the files in the region of the account, or you pay to move them.

## Semantic view

Build one when two tools calculate the same number, or when an AI agent will ask the data. Split by business area, not by database. Do not add synonyms unless a word is special to your company. Write descriptions as if for a new colleague: for an agent they are the most important part.

It does not repair a bad model. Duplicate keys give wrong answers there too, only in nicer words.

## Checked

Checked on 2026-12-31: [dynamic table decision guide](https://docs.snowflake.com/en/user-guide/dynamic-tables/decision-guide), [refresh modes](https://docs.snowflake.com/en/user-guide/dynamic-tables/refresh-modes), [supported queries](https://docs.snowflake.com/en/user-guide/dynamic-tables/supported-queries), [target lag](https://docs.snowflake.com/en/user-guide/dynamic-tables/target-lag), [costs](https://docs.snowflake.com/en/user-guide/dynamic-tables/cost), [frozen regions](https://docs.snowflake.com/en/user-guide/dynamic-tables/frozen-regions), [changing them](https://docs.snowflake.com/en/user-guide/dynamic-tables/modify), [clustering keys](https://docs.snowflake.com/en/user-guide/tables-clustering-keys), [automatic clustering](https://docs.snowflake.com/en/user-guide/tables-auto-reclustering), [temporary and transient tables](https://docs.snowflake.com/en/user-guide/tables-temp-transient), [hybrid tables](https://docs.snowflake.com/en/user-guide/tables-hybrid), [interactive analytics](https://docs.snowflake.com/en/user-guide/interactive), [Iceberg](https://docs.snowflake.com/en/user-guide/tables-iceberg), [Iceberg storage](https://docs.snowflake.com/en/user-guide/tables-iceberg-storage), [table design](https://docs.snowflake.com/en/user-guide/table-considerations), [cloning](https://docs.snowflake.com/en/user-guide/object-clone), [semantic view modeling](https://docs.snowflake.com/en/user-guide/views-semantic/best-practices-modeling).

Time Travel and fail-safe for hybrid tables were not checked. Limits and billing change, so look again before you promise a number.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
