# Lakehouse table failures: sign, cause, proof, repair

## A. Slow reading

| Sign | Cause | Prove | Repair |
|---|---|---|---|
| Minutes before the first row | Thousands of small files, or a very long list of metadata | Number of files and average size. Delta: `DESCRIBE DETAIL`. Iceberg: the metadata tables `files` and `manifests` | Compact. Iceberg: rewrite the manifests too. Then ask who creates the small files |
| Reads the whole table for one day | The filter does not fit the layout, or hides the column | The plan: files read against all files | Filter on the plain column. Change clustering or partitions |
| It was quick after compaction, and gets slower each day | Many updates with deletion vectors or delete files | Number of these files | Compact more often |
| Quick in one engine, slow in another | The other one cannot use the statistics or the clustering | Files read in both engines | Newer version of the reader, or a sorted copy for it |
| One task runs much longer | A few huge files, or one value with most of the rows | Largest file against the average | A target size. For skew, see `spark-tuning` |

## B. Storage grows and grows

| Sign | Cause | Repair |
|---|---|---|
| The folder has 9 TB, and the table says 1 TB | Old versions | Look at the retention. Dry run, show the result to the owner, then clean up |
| Nothing gets smaller after the cleanup | The list was cleaned, and the files were not, or the other way round | Both steps. In Iceberg: expire snapshots **and** orphan files |
| Files that belong to no version | Failed writes | Remove orphans, older than 3 days at least. Younger ones may belong to a write that is still running |
| Cleanup finds nothing, and the folder is full | A tag, a branch or a clone holds old versions | List them. Ask their owner |

## C. Errors when writing

| Message | Meaning | Repair |
|---|---|---|
| `ConcurrentAppendException`, `CommitFailedException` | Another writer changed the same part | Try again with the **new** state. Often? Then put a partition filter into the merge, or use one writer |
| `MERGE` finds several matches for one row | The source has the same key more than once | Keep only the newest row for each key, **before** the merge |
| Schema mismatch | A new or changed column | On purpose? Then change the schema with a command. Never let it grow by itself for important tables |
| Commits get slower over months | Thousands of versions, and long lists of metadata | Fewer commits, checkpoints, clean up metadata |

## D. Errors when reading

| Sign | Cause | Repair |
|---|---|---|
| "Unsupported reader version" or "feature not supported" | Somebody switched on a feature that this engine does not know | Update the reader. Removing features works only for some of them, and can need a complete rewrite. So test first |
| "File not found" in a long query | The cleanup removed files that this query still used | A retention longer than the longest query. Run it again |
| Deleted rows are still there, in **one** engine | It ignores deletion vectors or delete files, or it reads the Parquet files directly | Always read through the catalog. For this engine, compact so that the deletions are in the files |
| Different sums in two engines | Time zone, decimal numbers, or one of them reads an older version | Compare the version, and then one day, and then one row |
| The Iceberg side is behind the Delta side | The translation works with a delay | Normal. Show the age of the version |

## E. Somebody touched the files

- **Sign:** error about missing files, right after a "cleanup" in the storage, or a rule that deletes files after 90 days.
- **Prove:** the log of the storage, or its lifecycle rules.
- **Repair:** bring the files back from versioned storage. Without that: go back to a version whose files still exist, or load the missing part again from the source.
- **Prevent:** no lifecycle rules on table folders. No rights to delete for people. Only the engines write there.

## F. Time travel does not work

| Message | Cause | Repair |
|---|---|---|
| The version is not available anymore | It was cleaned up | Gone. Copies for auditors must be made on purpose |
| It works for 7 days, although the history shows 30 | The list is longer than the files | Raise the retention of the **files**, before you need it |

## G. The table is empty or much too small

Do not repair, and do not clean up. Look at the history: who wrote what, and how many rows? An overwrite by mistake is undone with one command, as long as the old files exist:

- Delta: `RESTORE TABLE ... TO VERSION AS OF ...`
- Iceberg: roll back to a snapshot with the procedure of your engine

Both change the table, so ask the owner. And first **stop the scheduled cleanup**.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
