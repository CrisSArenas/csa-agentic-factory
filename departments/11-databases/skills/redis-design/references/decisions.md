# Decisions for Redis and Valkey

## Which type?

| You need to | Type | Careful |
|---|---|---|
| Keep a value, count, or hold a flag | String | One value can have 512 MB. Stay under 100 KB as a rule of thumb |
| Read and change single fields of an object | Hash | Since Redis 7.4 and Valkey 9.0, single fields can have an expiry with `HEXPIRE` |
| Know if something was seen, or compare groups | Set | `SMEMBERS` on a large set blocks. Use `SSCAN` |
| Keep a ranking, or a list ordered by time | Sorted set | Cut it regularly with `ZREMRANGEBYRANK` |
| Hand out simple jobs, one receiver each | List | A job is lost if the worker dies after taking it, unless you use `LMOVE` to a second list |
| Hand out jobs with confirmation, or several groups of readers | Stream | Needs code for jobs that are never confirmed |
| Tell everyone who listens right now | Pub/Sub | Nothing is kept |
| Count different visitors, roughly | HyperLogLog | An estimate, not a number for an invoice |

Small hashes, sets and sorted sets are stored in a compact form. The default limits are 512 fields for a hash, 128 entries for a sorted set, and values up to 64 bytes. Above that, the same data needs clearly more memory. This explains jumps in memory after a small change.

## Which eviction policy?

| Content | Policy | Reason |
|---|---|---|
| Pure cache | `allkeys-lru` | The official good default. Needs no expiry to work |
| Cache where a few keys are always popular, and scans pass through | `allkeys-lfu` | One scan does not push out the popular keys |
| Cache with good guesses for the lifetime | `volatile-ttl` | Removes what ends soon |
| Sessions, queues, locks | `noeviction` | An error is better than a silent loss |
| Cache and state together | Two instances | Every policy is wrong for one of them |

All `volatile-...` policies act like `noeviction` when no key has an expiry. So one forgotten `EX` in the code becomes an outage some weeks later.

## Snapshot, log, or both?

| | RDB snapshot | AOF with `everysec` |
|---|---|---|
| Loss in a crash | Everything since the last snapshot. Default rules: after 1 hour with 1 change, 5 minutes with 100, or 1 minute with 10,000 | About one second |
| Restart | Fast | Slower |
| Backup | Good: one file, and it can be copied while the server runs | Not ideal |
| Cost | `fork`, and memory for changed pages | More writing to disk, and sometimes `fork` |

State: both. Cache: often none. AOF is **off** by default.

**Dangerous combination:** a primary without persistence that restarts by itself. It comes back empty, and the replicas copy the emptiness. Turn off one of the two.

## One server, Sentinel, or cluster?

| Situation | Choose |
|---|---|
| The data fits in one server, and some minutes without it are fine | One server |
| The data fits, but it must stay up | One primary with replicas, and at least three Sentinels on independent machines. Or a managed service |
| The data or the writes do not fit in one server | Cluster |
| One key gets too much traffic | None of these. See "Hot key" in [failures](failures.md) |

A cluster has 16,384 slots. Commands with several keys work only inside one slot. All three forms copy **asynchronously**, so a failover can lose confirmed writes. `min-replicas-to-write` and `WAIT` make the window smaller, and cost availability or time.

## Redis or Valkey?

| | Redis Open Source | Valkey |
|---|---|---|
| License | From version 8: your choice of RSALv2, SSPLv1 or AGPLv3. Version 7.2 and older: BSD with three clauses | BSD with three clauses |
| Behind it | Redis Ltd. | The Linux Foundation |
| Start | The original | A fork of Redis 7.2.4 |
| Move to it | | From Redis 7.2 and older: files, settings and clients fit. Data files of Redis 7.4 and newer **cannot** be read by Valkey |
| Newer commands | `DELEX` and `SET ... IFEQ` (8.4), `HOTKEYS` (8.6), `XNACK` (8.8) | `DELIFEQ` (9.0), `HEXPIRE` (9.0), `HOTKEYS` (9.2), `COMMANDLOG` (8.1) |

How to decide:

1. What does your cloud provider run and support? That usually decides it.
2. Do you sell a service in which customers use Redis itself, or do you change its source code? Then a lawyer must read the license. This page is not legal advice.
3. Does your code use search, JSON, time series or vector commands? They differ between the two. Test each command that you use.
4. If none of these points to one side, stay with what you have. Moving for its own sake brings no gain.

Write code only with commands that both have, and keep the door open.

## Checked

Checked on 2026-12-31, with Redis 8.12 and Valkey 9.2 as the newest series: [eviction](https://redis.io/docs/latest/develop/reference/eviction/), [persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/), [cluster](https://redis.io/docs/latest/operate/oss_and_stack/management/scaling/), [cluster specification](https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/), [replication](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/), [Sentinel](https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/), [locks](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/), [streams](https://redis.io/docs/latest/develop/data-types/streams/), [latency](https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/latency/), [memory](https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/memory-optimization/), [administration](https://redis.io/docs/latest/operate/oss_and_stack/management/admin/), [security](https://redis.io/docs/latest/operate/oss_and_stack/management/security/), [default settings](https://github.com/redis/redis/blob/unstable/redis.conf), [Redis licenses](https://redis.io/legal/licenses/), [Redis license file](https://github.com/redis/redis/blob/unstable/LICENSE.txt), [Valkey license](https://github.com/valkey-io/valkey/blob/unstable/COPYING), [move to Valkey](https://valkey.io/topics/migration/), [DELIFEQ](https://valkey.io/commands/delifeq/), [Valkey HOTKEYS](https://valkey.io/commands/hotkeys/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
