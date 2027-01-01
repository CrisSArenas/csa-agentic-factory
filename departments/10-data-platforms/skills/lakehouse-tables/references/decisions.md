# Decisions for lakehouse tables

## Delta or Iceberg?

| Question | Leads to |
|---|---|
| Databricks or Microsoft Fabric is the main engine | **Delta**. It is the home format there |
| Snowflake, Trino, Athena, BigQuery and Spark share tables, and no engine is the boss | **Iceberg**. The widest support for reading **and** writing |
| Only Spark, and nobody else | Both. Take the one that the team knows |
| You are not sure what comes in three years | Iceberg, or Delta with readable Iceberg metadata (UniForm) |

What really differs in daily work:

| | Delta | Iceberg |
|---|---|---|
| Layout | Liquid clustering, up to 4 columns | Hidden partitions. They can change without writing old data again |
| The filter | On the column itself | On the column itself. The reader does not need to know the partition |
| Catalog | Possible without one, by path | Necessary |
| Deleted rows | Deletion vectors | Version 2: delete files. Version 3: deletion vectors |
| Renaming columns | Needs column mapping | Always possible |
| Care | `OPTIMIZE`, `VACUUM` | Rewrite data files, expire snapshots, remove orphan files, rewrite manifests |

Do not choose by speed tests from the web. The size of the files and the order of the data make a larger difference than the format.

## How do others read a Delta table as Iceberg?

UniForm writes Iceberg metadata beside the Delta metadata, for the same files. Know before:

- It happens **after** the write. Iceberg readers are a little behind.
- They can only read, and not write.
- It needs certain table features, and it does not work together with all others. Look at the list for your version.

The other way, tools exist that translate metadata. Test them with your types before you plan with them.

## Partition, cluster or nothing?

| Table | Delta | Iceberg |
|---|---|---|
| Below 100 GB | Nothing, or clustering | Sort order, perhaps `months(date)` |
| 100 GB to some TB | Clustering by date and one id | `days(date)`, and sorted by the id |
| Very large, and filtered by an id with many values | Clustering by this id | `bucket(N, id)`, together with the date |

Rule for partitions: each one should have at least about 1 GB. 5 years of days are 1,825 partitions. With 50 GB in all, each has 27 MB. That is much too small: take months.

The sizes are rules of thumb. For Databricks, the official guide says: do not partition below 1 TB.

## Updates: now or later?

| Method | Writing | Reading | Good for |
|---|---|---|---|
| Copy on write | Writes complete files again | Quick | Few updates, many readers |
| Merge on read, or deletion vectors | Writes only a note about the changed rows | Must apply the notes, until compaction | Many small updates, streaming |

The second needs care. Without compaction, each reading gets slower, day by day.

## How long to keep old versions?

| Setting | Default |
|---|---|
| Delta, files that are no longer used | 7 days |
| Delta, history | 30 days |
| Iceberg, age of snapshots when you run the cleanup | 5 days, and at least 1 stays |
| Iceberg, orphan files | 3 days |

- A table with much change can hold many times its size in old versions. Calculate: change each day x days.
- A stream that reads the table must be faster than the cleanup. A stop of 8 days with 7 days of retention means a complete new start.
- **Deletion of personal data:** delete the rows, compact, and then remove the old versions. Only then is it gone. Write down the maximum number of days that this takes.

## Streaming into a table

Each commit makes files and a version. A commit every 10 seconds makes 8,640 versions a day. Ask: who needs it after 10 seconds? One minute gives 1,440, and five minutes 288. For Iceberg, also let old metadata files be deleted (`write.metadata.delete-after-commit.enabled`). It is off by default.

## Two writers?

| Situation | Choice |
|---|---|
| Both only add rows | Fine in both formats |
| One adds, one repairs old days | Separate by partition or cluster, and try again after a conflict |
| Two change the same rows | One writer with a queue before it. Conflicts are not an exception here, but the normal case |

## Checked

Checked on 2026-12-31: [Delta documentation](https://docs.delta.io/), [vacuum and history](https://docs.delta.io/delta-utility/), [deletion vectors](https://docs.delta.io/delta-deletion-vectors/), [UniForm](https://docs.delta.io/delta-uniform/), [clustering](https://docs.delta.io/delta-clustering/), [Iceberg maintenance](https://iceberg.apache.org/docs/latest/maintenance/), [settings](https://iceberg.apache.org/docs/latest/configuration/), [partitions](https://iceberg.apache.org/docs/latest/partitioning/), [schema changes](https://iceberg.apache.org/docs/latest/evolution/), [specification](https://iceberg.apache.org/spec/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
