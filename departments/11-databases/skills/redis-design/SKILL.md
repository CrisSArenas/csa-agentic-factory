---
name: redis-design
description: "Designs and repairs Redis and Valkey: data types, key names, expiry, eviction, persistence, cluster, caches, locks, queues with streams, and the choice between Redis and Valkey. Use when someone plans a cache, session store, rate limit, lock, queue or leaderboard, or sees OOM command not allowed, MISCONF, CROSSSLOT, MOVED, a low hit rate, latency spikes, a hot key, big keys, lost keys after a restart, or a database that falls over when the cache expires."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Redis design

Redis is simple until two things happen: the memory is full, or the server restarts. Decide what happens in both cases before you write the first key. Everything here is also true for Valkey, unless it says otherwise.

## When to use

- A new cache, session store, counter, lock, queue or leaderboard
- Memory grows, the hit rate is low, or there are latency spikes
- A question about cluster, persistence, or Redis against Valkey
- Not when data was deleted just now. Use `database-recovery`. Stop automatic restarts first
- Not for general slow pages. Use `performance`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `INFO`, `SLOWLOG GET`, `LATENCY DOCTOR`, `TTL`, `TYPE`, `MEMORY USAGE`, `SCAN` with a small `COUNT`, `CONFIG GET` | `CONFIG SET`, `DEL`, `UNLINK`, `EXPIRE`, `FLUSHDB`, `FLUSHALL`, `CLUSTER` changes, a restart, a failover |
| `redis-cli --bigkeys` on a replica | `KEYS`, `MONITOR`, `DEBUG`: they can stop or slow the whole server |

Commands run one after another. So one slow command makes **everyone** wait. `CONFIG GET requirepass` shows a password, so never put the output of `CONFIG GET *` into a report.

## Steps

### 1. Say what each kind of key is

| Kind | If it is gone | Examples |
|---|---|---|
| **Cache** | Slower, nothing else | Pages, query results |
| **State** | Users notice | Sessions, rate limits, carts |
| **Truth** | The business loses something | A queue of orders, balances |

Do not mix kinds in one instance. A cache wants eviction, and state does not. Databases with numbers (`SELECT 1`) do not help, because memory and eviction are shared. For truth, first ask if a real database should hold it, with Redis as a copy.

### 2. Choose the type by the operation

Write the operation, and then look in the [decisions](references/decisions.md). "Change one field of a user" is a hash. "Top 100" is a sorted set. A large JSON text that is read, changed and written back is the classic mistake: two writers lose each other's change.

### 3. Design the key

- Pattern: `app:kind:{id}:part`, for example `shop:cart:{8812}:items`
- The part in braces decides the slot in a cluster. Keys that are used together need the same braces. Do it on the first day, even without a cluster
- Put a version in the name of cached data: `shop:v3:product:77`. A new format then needs no flush
- No personal data in key names. They appear in logs and tools

### 4. Give every key an end

Each cache key gets a time to live **in the same command** as the value: `SET key value EX 300`. Add 10% to 20% of random time, so that not everything ends together. Remember that a plain `SET` removes an old expiry, unless you add `KEEPTTL`.

### 5. Decide what happens when memory is full

Set `maxmemory`. Then the policy: `allkeys-lru` for a pure cache, `noeviction` for state. The default policy is `noeviction`, so a cache that was never configured starts to **refuse writes** when it is full. Leave room: while a snapshot is written, a busy server can use up to twice its normal memory.

### 6. Decide what happens at a restart

| You can lose | Setting |
|---|---|
| Everything | No persistence |
| Some minutes | Snapshots (RDB) |
| About one second | AOF with `everysec`, and snapshots too |
| Nothing | Redis alone is the wrong place. `WAIT` lowers the risk, but does not remove it |

### 7. Protect what is behind the cache

Ask: "What happens to the database in the second when this key ends?" For keys with much traffic, use an early refresh by one worker. See [patterns](references/patterns.md). The cache must also be allowed to fail: short timeouts, and a limit on how many requests may go to the database at once.

### 8. Measure

```
INFO stats          keyspace_hits, keyspace_misses, evicted_keys, expired_keys
INFO memory         used_memory, maxmemory, mem_fragmentation_ratio
INFO persistence    rdb_last_bgsave_status, aof_last_write_status
SLOWLOG GET 20
```

Hit rate = hits / (hits + misses). Look at it for each kind of key in the application, because one busy key hides the bad ones.

### 9. Test the bad day

On a test system: fill the memory, stop the primary under load, and start with an empty cache. Write down what users see.

## Done when

- Each kind of key has a type, an end, an owner and a size
- `maxmemory`, the policy and persistence are set on purpose, and someone can say why
- The system was tested with an empty cache and with a stopped Redis
- The server is not reachable from the internet, and uses ACL users and TLS

## Common mistakes

- A lock that is released with `DEL`. It can delete the lock of the next owner.
- Believing that a lock in Redis makes money transfers safe.
- Using a cluster to repair a hot key. One key lives on one shard, however many shards there are.
- `INCR` and then `EXPIRE` as two commands. If the program stops between them, the counter stays forever.
- Turning on AOF in the file and restarting. The server may then start empty. Use `CONFIG SET appendonly yes` on the running server first.
- A queue with Pub/Sub. Whoever is not listening at that moment never gets the message.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You choose a type, a policy, persistence, cluster, or Redis or Valkey. Also licenses and the list of checked pages |
| [references/patterns.md](references/patterns.md) | You build a cache, a lock, a rate limit or a queue |
| [references/failures.md](references/failures.md) | You have an error message or a bad sign |
| [references/example.md](references/example.md) | You want to see a complete case |

Not connected to or approved by Redis or the Valkey project.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
