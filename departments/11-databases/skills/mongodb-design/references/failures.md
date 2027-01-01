# MongoDB failures: sign, cause, proof, repair

All commands here only read, unless it says **changes**.

## A. Queries are slow

| Sign | Cause | Proof | Repair |
|---|---|---|---|
| `COLLSCAN` in the plan | No index fits the filter | `explain` shows the stage | An index for this query (**changes**) |
| An index is used, and it is still slow | The index selects by a weak field first | `totalKeysExamined` is far above `nReturned` | New order: equality, sort, range |
| Stage `SORT`, and the time grows with the customer | The index has no sort field | The same query for a small customer is fast | Put the sort field after the equality fields |
| Few documents examined, still slow | Documents are large, or not in memory | `$bsonSize` of the documents, and disk reads during the query | Move large parts out, or read from another collection |
| Fast at night, slow by day | The working set does not fit in the cache | Cache numbers in `db.serverStatus().wiredTiger.cache` | Smaller documents and fewer indexes first. Memory after that |
| `ExceededMemoryLimit` or `QueryExceededMemoryLimitNoDiskUseAllowed` after an upgrade to 9.0 | One operation may now use 1 GB or 20% of the memory, whichever is greater. Before, there was no limit | The log has the message `Query exceeded the memory limit` with code 12932700 | Filter and project earlier. Do not simply raise the limit |
| `$lookup` takes most of the time | The foreign field has no index, or the join runs once for each of thousands of documents | Look at the `$lookup` stage in `explain("executionStats")` | Index the foreign field, and put `$match` and `$limit` before the join |

**Trap: "the index is there, so it is not the index".** `IXSCAN` only says that *an* index is used. The two numbers, keys examined and documents returned, say if it is the right one.

**Trap: the average looks fine.** One customer with 200,000 orders hides behind thousands with ten. Always ask for the slowest one.

## B. Documents grow

| Sign | Cause | Proof | Repair |
|---|---|---|---|
| `BSONObjectTooLarge` | A list without a limit reached 16 MiB | Sort by `$bsonSize` on a copy, and look at the top ten | Move the list to its own collection. Keep the newest few inside |
| Updates become slower month by month | A growing list inside, often with an index on it | The size of old documents against new ones | The same |
| Network use is high, and the pages are small | The app loads everything and shows three fields | The log shows `reslen` | A projection today, a better shape later |

Find the largest documents. Run this on a copy or a secondary, because it reads the whole collection:

```
db.orders.aggregate([
  { $project: { size: { $bsonSize: "$$ROOT" } } },
  { $sort: { size: -1 } }, { $limit: 10 }
])
```

## C. Writes fail or disappear

| Sign | Cause | Proof | Repair |
|---|---|---|---|
| A saved record is gone after a failover | It was written with `w: 1`, and was not copied before the primary stopped | A folder `rollback` with BSON files in the data path, and `rollback file` in the log | Use `majority`. Look into the files before you delete anything |
| `w: 1` although nobody set it | A replica set with an arbiter: the default falls back to `w: 1` if there are not more data members than the majority | Count the members with data in `rs.conf()` | Replace the arbiter with a member that holds data |
| Write concern error after `wtimeout` | Too few members confirmed in time | `rs.status()` | The write is **not** undone. Check before you write again |
| `WriteConflict` inside transactions | Two transactions change the same document | The same document in both | Short transactions, a retry of the **whole** transaction, and no shared counter |
| A transaction is aborted after 60 seconds | The default lifetime is one minute | Its duration in the log | Split the work. Do not raise the limit first |
| `TooManyOpenTransactions`, from 9.0 | More than 10,000 open transactions | Sessions that are never ended | Find the code that forgets to end them |
| `Document failed validation` | A validator rejects it | `db.getCollectionInfos({name: "orders"})` | Read which rule failed. Do not bypass the validator |
| The user saves, reloads, and sees the old value | The read went to a secondary | `readPreference` in the connection string | Read from the primary for this page, or use a causally consistent session |

## D. Expiry with TTL

| Sign | Cause |
|---|---|
| Documents stay longer than expected | The task runs every 60 seconds and needs time for large deletes. It never promises an exact moment |
| Nothing is deleted | The field is not a date. A text that looks like a date does not count |
| Nothing is deleted, and the index has two fields | Compound indexes ignore the option |
| A large load on all members at once | An old collection received a TTL index, and everything expired together. Delete in small batches first |

If a document must not be *visible* after a moment, add the time to the query. Do not trust the TTL for security.

## E. Replica set

| Sign | Cause | Proof |
|---|---|---|
| A secondary falls behind | Slow disk, heavy load there, or a large import | `rs.printSecondaryReplicationInfo()` |
| A member cannot catch up and needs a full copy | It was away longer than the oplog reaches back | `rs.printReplicationInfo()` shows the window in hours |
| An index build hangs | A voting member with data cannot be reached, and the build waits for it | `rs.status()` and `db.currentOp()` |

## F. Sharding

| Sign | Cause | Repair |
|---|---|---|
| One shard takes all inserts | The key always goes up | Hash it, or reshard with another first field |
| Jumbo chunks | One value holds too many documents | Add a field to the key with `refineCollectionShardKey` |
| More shards, same speed | The queries do not contain the key, so every shard answers | Check `SHARD_MERGE` and the number of shards in `explain` |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
