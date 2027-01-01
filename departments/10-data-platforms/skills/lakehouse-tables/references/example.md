# Example: 40 minutes for one day of data

*Made up. The arithmetic is real. Iceberg, written by a stream, read by Trino and Spark.*

## 1. The complaint

> "The report for yesterday took 2 minutes in January. Now it takes 40. The table has only doubled."

## 2. Look at the files

| | January | Now |
|---|---|---|
| Data | 2.1 TB | 4.2 TB |
| Files | 9,000 | **2,900,000** |
| Average size | 233 MB | 1.4 MB |
| Snapshots | 300 | 242,000 |

Twice the data, and 322 times the files. So the question is not "why is the query slow", but "who writes these files?"

## 3. Who writes?

In February, the stream was changed from "every 15 minutes" to "every 5 seconds", because somebody wanted "real time". It runs with 12 parallel writers.

```
Each day: 24 x 60 x 60 / 5 = 17,280 commits
          17,280 x 12 writers = 207,360 files
```

After 14 days, that is 2.9 million. Older days had been compacted by hand once. Since then, nobody did.

## 4. Who needs it after 5 seconds?

We ask. The dashboard refreshes every 5 minutes. Nobody reads it faster.

**Change 1:** a commit every 2 minutes, and one writer for each file:

```
24 x 60 / 2 = 720 commits a day. With 4 writers: 2,880 files. That is 72 times less.
```

## 5. Ideas that we did not take

| Idea | Why not |
|---|---|
| A larger cluster for the report | It opens 207,000 files for one day. Twice the machines open them in half the time, each day, for money |
| Partitions by hour | 24 times more folders, and the files stay small |
| Delete the old snapshots at once | It saves storage, but the report does not get faster. That comes later |

## 6. Repair the past

With a yes from the owner, and in this order:

1. **Compact** day by day, the newest first. Target 512 MB. Each day has 47 GB, so about 92 files. The stream keeps writing. Only closed days are touched, so there is no conflict.
2. **Test** each engine: rows and sums of three days, before and after. Equal.
3. **Expire snapshots** older than 7 days. 242,000 become about 121,000, because the last week still has the old rhythm. A week later, only 720 x 7 = 5,040 are left. That is the normal state.
4. **Rewrite manifests,** because the list itself had become long.
5. **Remove orphan files,** older than 3 days, first as a dry run: 1.1 TB.

## 7. The result

| | Before | After |
|---|---|---|
| Files for one day | 207,360 | 92 |
| Report for yesterday | 40 min | 48 s |
| Planning alone | 6 min | 2 s |
| Storage | 7.9 TB | 4.3 TB |
| Age of the newest data | 5 s | 2 min |

The last line is a price. It was named, and accepted by the owner of the dashboard.

## 8. So that it stays

- Compaction each night for the day before, and expiring snapshots after that
- An alert when the average file of a closed day is below 100 MB
- A new rule: who wants a shorter time between commits writes down who reads it, and what it costs

## What to notice

- "Only doubled" was true for the data, and wrong for the files.
- The query was innocent. The cause was a setting in the writer, changed two weeks before somebody complained.
- The order of the repair matters: first stop the cause, then clean up.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
