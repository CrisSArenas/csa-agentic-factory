# Patterns: cache, lock, limit, queue

## Cache beside the database

```
read:   value = GET key
        if missing: value = database, SET key value EX 300 (plus random)
write:  change the database first, commit, then delete the key
```

Delete after a write, and do not set the new value. Two writers can otherwise leave the older value in the cache. A small gap stays: a slow reader can still store an old value after the delete. The expiry limits how long that lasts. So choose the expiry as the longest time a wrong value may be shown.

**Values that do not exist** must be cached too, for a short time such as 30 seconds. Otherwise each request for an unknown id goes to the database.

## Stampede: many requests, one missing key

With 500 requests per second and a query of 2 seconds, one expired key sends 1,000 requests to the database. Three ways out:

| Way | How | Choose it when |
|---|---|---|
| **Refresh early, show the old value** | Store `fresh_until` inside the value. The key itself lives much longer. After `fresh_until`, one worker renews it, and all others use the old value | Popular keys, and an old value is acceptable. The best default |
| **One builds, others wait** | `SET lock:key token NX PX 10000`. Who does not get it waits a little, and reads again | An old value is not acceptable |
| **Renew by schedule** | A job writes the key every minute | A few known keys, such as the home page |

Random expiry helps against many keys that end together. It does not help with one popular key.

## Lock

```
SET lock:report:77 RANDOM_TOKEN NX PX 30000
```

Release it only if the token is still yours, in one step. In Redis from 8.4: `DELEX key IFEQ token`. In Valkey from 9.0: `DELIFEQ key token`. Everywhere else, a small script:

```lua
if redis.call("GET", KEYS[1]) == ARGV[1] then
  return redis.call("DEL", KEYS[1])
end
return 0
```

**What this lock can do:** save double work. Two reports at once cost time and nothing else.

**What it cannot do:** promise that only one is working. Two ways to two owners:

1. The owner pauses, for example for garbage collection or a slow disk. The lock expires, and another takes it. The first one wakes up and continues.
2. The primary stops before the lock was copied. The replica becomes primary, and gives the lock again.

Redlock, with a majority of independent servers, helps with the second case. It does not help with the first. When a second owner would do harm, the **target** must refuse: a unique key, a version number in the `WHERE` clause, or a number that only goes up and is checked by the target. If the target is one SQL database, use its own locks, and leave Redis out.

## Rate limit

Count in a window of fixed length. Both commands must run together, so use a script:

```lua
local n = redis.call("INCR", KEYS[1])
if n == 1 then redis.call("EXPIRE", KEYS[1], ARGV[1]) end
return n
```

At the border of two windows, a user can send twice the limit in a short time. If that matters, keep the times in a sorted set, and count the last 60 seconds. It costs one entry for each request.

Decide what happens when Redis does not answer. For a limit on a public page, let the request pass. For a limit on login attempts, refuse or use a second limit.

## Queue with a stream

| Step | Command |
|---|---|
| Add, and limit the length | `XADD jobs MAXLEN ~ 100000 * type mail id 88` |
| Group, once | `XGROUP CREATE jobs workers $ MKSTREAM` |
| Take | `XREADGROUP GROUP workers w1 COUNT 10 BLOCK 5000 STREAMS jobs >` |
| Confirm after the work | `XACK jobs workers ID` |
| Take over from a dead worker | `XAUTOCLAIM jobs workers w2 60000 0` |
| See what hangs | `XPENDING jobs workers` |

Rules:

- A message can arrive **twice**. Make the work safe to repeat, with an id in the target.
- `XAUTOCLAIM` needs a time longer than the slowest normal job. Otherwise two workers do the same job.
- Read the number of deliveries. After 5 tries (a rule of thumb), move the message to a second stream, and tell a person. One bad message can otherwise stop everything.
- `MAXLEN` deletes messages that nobody has read yet. Set an alert on the delay, and make the length fit the longest pause you accept.
- Use `noeviction` and persistence. A stream in a cache instance can vanish as a whole.

If you need weeks of history, replay for many teams, or more than one region, look at `kafka-design`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
