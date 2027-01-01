# Running MongoDB: consistency, memory, replica sets

## Write and read concern in practice

| Setting | Promise | Use |
|---|---|---|
| `w: "majority"` (default) | Most data members have written it. It survives a failover | Everything a person would miss |
| `w: 1` | Only the primary has it. It can be rolled back | Data you can produce again |
| `w: 0` | Nothing. It is also never retried | Almost never |
| read `local` (default) | The newest data of this member. It may be rolled back later | Normal pages |
| read `majority` | Only data that survives a failover. It can be a little older | Decisions that start something outside, such as a payment |
| read `linearizable` | Sees every confirmed write. Slow | Single documents, always with `maxTimeMS`, because it can wait forever |
| read `snapshot` | One moment across documents and shards | Inside transactions, and for reports that must add up |

Write concern and read concern belong together. A `majority` write is safe, but a `local` read on another member may still not show it.

Set `wtimeout`. Without it, a write waits without end when too few members are there. When the time is over, the write is **not** undone. So the code must check, and not blindly repeat.

## Retry without doing it twice

- Drivers repeat a single write once after a network error, by default. `insertMany` and `updateOne` are covered. Updates of many documents (`updateMany`, `deleteMany`) are not.
- Writes inside a transaction are not repeated one by one. Repeat the whole transaction. Use the callback form of the driver, because it does this correctly.
- So the callback can run **more than once**. Keep emails, payments and counters outside.
- Give each business action its own unique id with a unique index. Then a second run fails cleanly instead of charging twice.

## Transactions: limits to know

| Limit | Value |
|---|---|
| Lifetime | 60 seconds (`transactionLifetimeLimitSeconds`) |
| Open at the same time, from 9.0 | 10,000 (`maxConcurrentMultiDocumentTransactions`) |
| Size | Many oplog entries are allowed, each up to 16 MB |
| Reads | Always from the primary |
| Schema changes at the same time | A new index on the same collection waits behind the transaction, and new work waits behind the index. Plan them apart |

## Memory

The cache of WiredTiger is by default the larger of 50% of (memory minus 1 GB) and 256 MB. On a server with 64 GB, that is 31.5 GB. The rest is used by the system for files, so raising it is usually wrong.

In a container, check the number. The database may see the memory of the host and not the limit of the container. Then set the size yourself.

Rule of thumb: indexes plus the documents of a normal hour should fit in the cache. If not, reads go to the disk, and everything becomes slow at once and not step by step.

Huge pages: turn Transparent Hugepages **on** for version 8.0 and newer, and **off** for 7.0 and older. Many old guides still say "always off".

## Replica set checklist

- [ ] Three members that hold data, in three places. An arbiter saves a little money and weakens the default write concern
- [ ] All members the same size. A small secondary becomes a slow primary on the worst day
- [ ] The oplog covers the longest maintenance **and** the time for a restore from backup. The default is 5% of the free disk, from 990 MB up to 50 GB
- [ ] `oplogMinRetentionHours` is set, if you promise a number of hours
- [ ] Names, not IP addresses, in the configuration
- [ ] An alert on lag, on the oplog window and on free disk

## Index builds

They hold a strong lock only at the start and at the end. All data members build at the same time, and the primary waits for a quorum of them. So check before you start: every member is up, there is enough disk, and no long transaction is open. Build outside the busy hours. Up to three builds run at once by default, and each uses memory.

## Backup: what each way can do

| Way | To a point in time? | Good for |
|---|---|---|
| Atlas cloud backup, or Ops Manager and Cloud Manager | Yes, when it is turned on | Production |
| Snapshot of the disk | Only the moment of the snapshot. Journal and data must be on the same volume | Self-run replica sets |
| `mongodump` with `--oplog` | Only the end of the dump | Small systems, and single collections |
| Delayed member | Goes back by its delay, for example one hour | A dropped collection. It is not a backup |

A delayed member must be hidden, have priority 0 and should have no vote. Otherwise it can slow down every `majority` write. For the restore itself, use `database-recovery`.

## Checked

Checked on 2026-12-31, when 9.0 was the newest stable version and 8.0 and 7.0 were still supported: [release notes 9.0](https://www.mongodb.com/docs/manual/release-notes/9.0/), [limits](https://www.mongodb.com/docs/manual/reference/limits/), [embedding](https://www.mongodb.com/docs/manual/data-modeling/embedding/), [references](https://www.mongodb.com/docs/manual/data-modeling/referencing/), [equality, sort, range](https://www.mongodb.com/docs/manual/tutorial/equality-sort-range-guideline/), [explain](https://www.mongodb.com/docs/manual/reference/explain-results/), [index builds](https://www.mongodb.com/docs/manual/core/index-creation/), [hidden indexes](https://www.mongodb.com/docs/manual/core/index-hidden/), [TTL](https://www.mongodb.com/docs/manual/core/index-ttl/), [write concern](https://www.mongodb.com/docs/manual/reference/write-concern/), [read concern](https://www.mongodb.com/docs/manual/reference/read-concern/), [transactions](https://www.mongodb.com/docs/manual/core/transactions-production-consideration/), [retryable writes](https://www.mongodb.com/docs/manual/core/retryable-writes/), [shard keys](https://www.mongodb.com/docs/manual/core/sharding-choose-a-shard-key/), [resharding](https://www.mongodb.com/docs/manual/core/sharding-reshard-a-collection/), [validation levels](https://www.mongodb.com/docs/manual/core/schema-validation/specify-validation-level/), [WiredTiger](https://www.mongodb.com/docs/manual/core/wiredtiger/), [oplog](https://www.mongodb.com/docs/manual/core/replica-set-oplog/), [operations checklist](https://www.mongodb.com/docs/manual/administration/production-checklist-operations/), [backups](https://www.mongodb.com/docs/manual/core/backups/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
