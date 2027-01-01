# Redis failures: sign, cause, proof, repair

All commands here only read, unless it says **changes**.

## A. Memory

| Sign | Cause | Proof | Repair |
|---|---|---|---|
| `OOM command not allowed when used memory > 'maxmemory'` | Full, and the policy may not remove anything | `CONFIG GET maxmemory-policy`, and `INFO keyspace`: compare `keys` with `expires` | Cache: `allkeys-lru` (**changes**). State: find what grows |
| Memory only goes up | Keys without an end | Nearly all keys are missing in `expires` | Add the expiry in the code, and then to old keys in small steps |
| The process is killed by the system | `maxmemory` is missing or too close to the real memory | The kernel log, and the time of the last `bgsave` | Leave room for the snapshot. Under many writes it can need up to twice the memory |
| `mem_fragmentation_ratio` is high after a mass delete | The process keeps the memory of its peak | Compare with `used_memory_peak` | Often nothing. New keys use the free space again |
| Hit rate falls, and `evicted_keys` rises | The cache is too small, or someone scans everything | Which kind of key has the misses? | Larger, or shorter expiry for unpopular keys, or `allkeys-lfu` |

## B. Slow

| Sign | Cause | Proof | Repair |
|---|---|---|---|
| Spikes, and one command in `SLOWLOG` | `KEYS`, `SMEMBERS`, `HGETALL`, `LRANGE 0 -1` or a large script | `SLOWLOG GET 20`. It records from 10 ms and keeps 128 entries by default | `SCAN` forms, smaller structures |
| Spikes at the same rhythm as the snapshots | `fork` takes long with much memory | `latest_fork_usec` in `INFO stats` | Smaller instances, snapshots on a replica |
| Spikes after `fork`, and much extra memory | Transparent Huge Pages are on | `cat /sys/kernel/mm/transparent_hugepage/enabled` | Turn them off (**changes**). MongoDB 8 wants the opposite, so do not put both on one host |
| Spikes when many keys end in the same second | The server repeats the cleaning while more than 25% of the tested keys are expired | `expired_keys` jumps | Random part in the expiry |
| A delete stops the server | A very large key with `DEL` | `MEMORY USAGE key` | `UNLINK` frees the memory in another thread |
| `SLOWLOG` is empty, and the app is still slow | The time is lost in the network, in the connection pool, or in many single calls | `redis-cli --latency` from the app server | Pipelines, a pool of the right size, smaller values |

**Trap:** the slow log counts only the running time of a command. Waiting behind another one is not in it. So the command that suffers is not the command that causes it.

## C. Hot key and big key

| | Hot key | Big key |
|---|---|---|
| Sign | One shard is at 100%, the others sleep | Uneven memory, timeouts when it is read or moved |
| Find | `HOTKEYS` (Redis 8.6, Valkey 9.2), or `redis-cli --hotkeys` with an LFU policy, or counters in the app | `redis-cli --bigkeys` or `--memkeys`, on a replica |
| Repair | A very short cache in the app itself, such as 1 second. Or several copies with different names | Split by id or by time. Read in parts |
| Does not help | More shards | More memory |

## D. Cluster

| Sign | Cause | Repair |
|---|---|---|
| `CROSSSLOT Keys in request don't hash to the same slot` | One command with keys in different slots | The same part in braces, for keys that belong together. Not the same for everything, or all is on one shard again |
| `MOVED 3999 10.0.0.5:6379` reaches the user | The client does not know about clusters | Turn on the cluster mode of the client library |
| `TRYAGAIN` | The slot is being moved, and the keys are in two places | Repeat after a short wait |
| Writes are gone after a failover | Copies are asynchronous, or the old primary was cut off | Expected. Decide if this data belongs here. See step 6 in the skill |

## E. Persistence and restart

| Sign | Cause | Repair |
|---|---|---|
| `MISCONF Redis is configured to save RDB snapshots, but it's currently unable to persist to disk` | The last snapshot failed: disk full, rights, or no memory for `fork` | Read the server log and repair that. Setting `stop-writes-on-bgsave-error` to `no` only hides it |
| Empty after a restart | No persistence, wrong folder, or AOF was turned on only in the file | **Stop, and change nothing.** Copy the data folder first, then use `database-recovery` |
| Replicas are empty too | An empty primary came back, and they copied it | Look for snapshots on the replicas, before the next one overwrites them |
| `READONLY You can't write against a read only replica` | The app still talks to the old primary after a failover | Connect through Sentinel, the cluster client or the service name |

## F. Streams

| Sign | Cause | Repair |
|---|---|---|
| The number in `XPENDING` grows | Workers die, or forget `XACK` | `XAUTOCLAIM` in each worker, and an alert |
| The same message fails again and again | Nobody reads the number of deliveries | A second stream for bad messages |
| Messages are missing | `MAXLEN` was smaller than the delay, or eviction | Compare the oldest id with the last one that was read |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
