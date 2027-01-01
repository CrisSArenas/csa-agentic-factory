---
name: mongodb-design
description: "Designs and repairs MongoDB collections: what to embed and what to reference, indexes that fit the queries, explain output, transactions, write and read concern, shard keys, schema validation and replica set operations. Use when someone designs a MongoDB or Mongoose schema, asks embed or reference, sees COLLSCAN, a slow find or aggregation, BSONObjectTooLarge, WriteConflict, documents that grow too big, a secondary that lags, or wants to shard a collection."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# MongoDB design

In MongoDB, the queries decide the shape of the data. So write down the queries first, and only then draw a document. Most slow MongoDB systems are not missing a shard. They have documents that carry data nobody asked for, or an index in the wrong order.

## When to use

- A new collection, or a schema moved over from a relational database
- A slow query, a large document, or an array that never stops growing
- A question about transactions, write concern, lost writes or stale reads
- Before anyone shards a collection
- Not for choosing between MongoDB and another database. Ask `database-lead`
- Not when data is lost or damaged right now. Use `database-recovery`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `find` with a limit, `countDocuments` on an indexed filter, `getIndexes`, `$indexStats`, `explain("queryPlanner")`, `rs.status()`, `sh.status()` | `createIndex`, `dropIndex`, `hideIndex`, `collMod`, `shardCollection`, `reshardCollection`, any update or delete |
| `explain("executionStats")` on a copy | `explain("executionStats")` on a busy production server: it runs the query |
| Reading the slow query log | `db.setProfilingLevel(2)`: it records every operation |
| `validate` on a copy | `validate` in production, and a TTL index: it deletes data |

Work on a copy or a secondary where you can. Never paste a connection string into a chat or a report. It contains the password.

## Steps

### 1. List the operations

One line for each: what it reads or writes, how often, how many documents, how fast it must be, and if it may be slightly old. Ten lines are usually enough. Mark the three that matter most.

If nobody can give numbers, take them from the slow query log or `$queryStats`. In version 9.0, `$queryStats` samples 1% of the operations by default, so small numbers there do not mean rare queries.

### 2. Choose the shape

For each relation, ask in this order:

1. Is it read together almost every time? Then embed.
2. Can the list grow without a limit? Then do **not** embed it, whatever the answer to 1 was.
3. Does the inner part change often, or is it copied into many documents? Then reference it.
4. Is it needed alone? Then it gets its own collection.

Write the largest document you can imagine in bytes. The hard limit is 16 MiB, but trouble starts long before that: a document is read and cached as a whole. The [decisions](references/decisions.md) page has the mixed forms, such as keeping the last few items inside.

### 3. Give each important query one index

Order the fields: **equality, then sort, then range**. If the range is very selective, put it before the sort and accept a sort in memory. Then remove indexes that are a prefix of another one, because each index makes every write slower.

### 4. Read explain, not the clock

```
db.orders.find({customerId: 42}).sort({createdAt: -1}).limit(20).explain("executionStats")
```

| Look at | Good | Bad |
|---|---|---|
| `totalDocsExamined` against `nReturned` | Near 1 to 1 | Hundreds to one: the index does not select enough |
| `totalKeysExamined` against `nReturned` | Near 1 to 1 | Much higher: wrong field order |
| Stage `SORT` | Absent | The index does not give the order |
| Stage `COLLSCAN` | Only on tiny collections | No usable index |

Test with the customer who has the most data, not with an average one. An index can look perfect for 99% of the users and fail for the biggest.

### 5. Decide how safe a write must be

The default write concern is `majority`, and the default read concern is `local`. Keep both unless there is a written reason. A change to one document is always atomic, so a good shape often removes the need for a transaction. See [operations](references/operations.md) for failover, retries and transactions.

### 6. Protect the shape

Add a `$jsonSchema` validator for required fields and types. On a collection with old data, start with `validationAction: "warn"`, count what would fail, repair it, and only then switch to `"error"`.

### 7. Shard only with numbers

First show that one replica set cannot do it: the disk, the working set or the write rate. Then test the key with `analyzeShardKey` on sampled queries. A good key has many values, no value that dominates, does not only go up, and appears in the most frequent queries.

### 8. Change it without a stop

Add the new field or collection, write to both, copy old data in small batches, compare, switch the readers, and remove the old part last. Each step can go back. The [example](references/example.md) shows one.

## Done when

- Each important query has an index, and its explain output for the **largest** tenant is saved
- The largest possible document is calculated and far below 16 MiB
- No list grows without a limit
- Write concern, read concern and the retry of each transaction are written down
- A restore was tested, or it is clearly reported that it was not

## Common mistakes

- Copying the tables of a relational database one to one, and joining them with `$lookup` on every page.
- Embedding "because that is how MongoDB works", without asking how long the list can become.
- Adding a shard to repair a missing index. The slow query is then slow on every shard.
- Reading from secondaries to win speed, and then wondering why a user does not see what he just saved.
- Dropping an index that shows zero use on one member. `$indexStats` counts for one node only, and starts again after a restart. Hide it first.
- Putting `retry` around a transaction that also sends an email.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You choose the shape, an index, a shard key or a validator |
| [references/failures.md](references/failures.md) | You have a sign or an error message |
| [references/operations.md](references/operations.md) | Consistency, transactions, replica sets, memory, backup. Also the list of checked pages |
| [references/example.md](references/example.md) | You want to see a complete case |

MongoDB publishes an official MCP server. Use it for reading when it is installed, with a read-only user. Not connected to or approved by MongoDB.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
