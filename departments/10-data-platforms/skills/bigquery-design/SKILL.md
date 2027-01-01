---
name: bigquery-design
description: "Designs BigQuery datasets and tables that stay correct, cheap to read and safe to share: location, partitioning, clustering, nested data, materialized views, batch and streaming loads, external and Iceberg tables, row and column security. Use when someone creates or reviews BigQuery tables, asks 'should I partition or cluster', gets 'Cannot query over table without a filter', 'too many partitions', duplicate rows after streaming, or a row policy that vanished."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# BigQuery design

BigQuery has no indexes to add later and no server to make larger. What a query reads is decided by two things: which columns it names, and how the table is cut and sorted. So design from the questions people ask, not from the source system.

Not connected to or approved by Google.

## When to use

- New datasets or tables, or a review before production
- A table that is slow or expensive because every query reads all of it
- A choice between loading and streaming, or between native, external and Iceberg tables
- Hiding rows or columns from some users
- Not for an existing bill that is too high. Use `bigquery-cost`
- Not for the business model itself (facts, dimensions, keys). Use `data-model` first

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Dry runs, `INFORMATION_SCHEMA`, `bq show`, `bq head` | `CREATE OR REPLACE`, `DROP`, `TRUNCATE`, partition expiration on a table with data |
| New tables in a development dataset | Any row policy, policy tag or grant in production |
| Comparing bytes before and after | Changing the storage billing model. You cannot change it again for 14 days |

`CREATE OR REPLACE TABLE` also deletes every row policy on the table. That is a data leak, not a detail. See [security](references/security.md).

## Steps

### 1. Settle what cannot be changed later

- **Location.** It is fixed when the dataset is created, and one query cannot join tables in different locations. Ask where the data must legally stay, and where the sources and the buckets are.
- **Dataset border.** One dataset for one owner and one audience. Access, default expiration, time travel and storage billing are all set there.

You see: one line with project, dataset, location and owning group.

### 2. Write down the five real questions

For each: the filter columns, the columns it returns, how often it runs, and who waits for it. `INFORMATION_SCHEMA.JOBS` shows them when the data already exists.

### 3. Cut and sort the table

```
Is there a date or number that almost every query filters on?
|-- no  -> no partitions. Cluster by the most used filters
`-- yes -> is one partition about 10 GB or more on average?
           |-- yes -> partition by it, and cluster by the next filters
           `-- no  -> use month or year, or only cluster
```

- At most **four** clustering columns, and the order counts. A filter on the second column without the first does not help.
- At most **10,000** partitions for each table, and **4,000** changed by one job. A backfill of 12 years by day needs several jobs.
- Partition borders are in **UTC**. If the business day is another one, store the business date as its own `DATE` column.

More in [decisions](references/decisions.md).

### 4. Choose the shape of the rows

Put children inside the parent (`ARRAY<STRUCT<...>>`) when they are always read together and never change alone, such as order lines. Keep them apart when they have their own life, such as customers. Keys are not enforced: a declared primary key that is not unique can give **wrong results**, because the optimizer believes it.

### 5. Choose how data arrives

Batch loads use a free shared pool. Stream only when someone acts within minutes. For streaming, take the Storage Write API (gRPC). Then decide, in writing, what a retry does: the default stream can deliver a row twice.

### 6. Put the guards in the table

```sql
create table shop.events (
  event_id     string    not null options (description = 'From the client. Not unique: at least once'),
  event_date   date      not null options (description = 'Business date, Europe/Berlin'),
  event_at     timestamp not null,
  customer_id  string,
  page_type    string
)
partition by event_date
cluster by customer_id, page_type
options (
  description = 'One row is one page event. Owner: group web-analytics',
  require_partition_filter = true,
  partition_expiration_days = 400
);
```

Expiration deletes data without asking. Get the number of days from the owner, in writing.

### 7. Decide who sees what

Grant to groups, on the dataset. For parts of a table choose between authorized views, row policies, policy tags and separate tables with [security](references/security.md). Row and column rules do not exist in the Standard edition.

### 8. Prove it with real bytes

1. Dry run of the five questions: partitions show here.
2. Run them once without cache (`--nouse_cache`) and read the billed bytes: clustering shows **only** here, because a dry run gives the upper limit.
3. Load one day twice, and compare counts and sums.
4. Ask as a user who must be refused.
5. After a week, run `scripts/partition_health.sql` for size and skew.

## Done when

- The five questions have bytes before and after, and each one prunes or has a reason why not
- A second load changes nothing, or the number of duplicates is known and accepted
- Every table and column has a description, and a group is the owner
- A user without rights was refused, and a user with a row policy saw only the right rows
- Expiration, time travel and location are agreed, and written in the code that creates the table

## Common mistakes

- Daily partitions for a table of 20 GB. Hundreds of tiny partitions are slower than one clustered table.
- Trusting `LIMIT 10`. On a table without clustering it reads everything.
- Filtering with a subquery: `where event_date = (select max(d) from t)` does not prune. Read the value first, then use it.
- Clustering an old table with `ALTER` and expecting old data to be sorted. Only new data is.
- One table for each day (`events_20260101`) instead of partitions.
- A row policy tested only with an administrator.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You choose layout, shape, load path, view type or storage format |
| [references/failures.md](references/failures.md) | You have an error message, or numbers that are wrong |
| [references/security.md](references/security.md) | Some people may not see everything |
| [references/example.md](references/example.md) | You want to see a full design with numbers |
| `scripts/partition_health.sql` | Partition count, size and skew for one dataset. Only reads |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
