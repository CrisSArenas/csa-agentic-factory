# Example: the shop stops for some seconds, every minute

*The company and all numbers are made up.*

## 1. The problem in one line

> Since the campaign began, the home page gives errors for about 10 seconds in every minute. The database is at its limit. Someone asks for a Redis cluster with 6 nodes.

## 2. What is there

| Fact | Value |
|---|---|
| Key `home:v1`, one JSON text | 180 KB |
| Expiry | `EX 60` |
| Requests for the home page | 2,000 per second |
| Query to build the page | 4 seconds |
| Connections the database allows | 200 |
| App servers | 12, with 4 processes each: 48 processes |

## 3. Look, read-only

```
> INFO stats
keyspace_hits:...   evicted_keys:0
> TTL home:v1
(integer) 7
> CONFIG GET maxmemory-policy
noeviction
> SLOWLOG GET 5
(empty)
```

The app counted its errors by second. They begin each time when the TTL reaches 0.

## 4. The ideas

| Idea | If true, I would see | Found |
|---|---|---|
| Redis has too little memory | Evictions or `OOM` errors | No, 0 evictions, 40% used |
| Redis is too slow | Entries in the slow log | No |
| The network to Redis is full | Close to the limit of the line | Not full, but high: 2,000 x 180 KB = 360 MB per second |
| All requests build the page at once when the key ends | The same query many times in the database | **Yes:** 200 connections, all with the same query |

**Given up: the cluster.** One key lives in one slot, and so on one node. With 6 nodes, this key would still get all 2,000 requests, and would still end every 60 seconds.

The arithmetic fits the sign. For the 4 seconds of the query, 2,000 x 4 = 8,000 requests find no key. 200 get a connection, and the rest wait or fail. Because 200 equal queries slow each other down, 4 seconds become about 10.

## 5. The repair

**First, within the hour:** the owner agreed to a small change. A scheduled job builds the page every 30 seconds, and the key gets `EX 600`. If the job fails for a moment, the old page stays for up to 10 minutes. The errors stop.

**Then, the real one:**

1. The value contains `fresh_until`, 60 seconds ahead. The key itself lives for 600 seconds.
2. A process that reads a value after `fresh_until` tries `SET lock:home TOKEN NX PX 10000`. If it gets the lock, it builds the page. All others show the old one.
3. Each process keeps the page in its own memory for 1 second. So Redis gets at most 48 reads per second for it, not 2,000. That is 48 x 180 KB = 8.64 MB per second.

Is the lock safe enough? If the build needs more than 10 seconds, a second process may build too. That costs one more query and harms nobody. So a simple lock is right here. For a payment it would not be.

Also added: if Redis does not answer within 50 ms, the app shows its own last copy. And at most 5 requests at a time may build pages in the database.

## 6. The proof

On the test system with the same load:

| | Before | After |
|---|---|---|
| Queries for the home page in one minute | Up to 8,000 tries | 1 |
| Errors in one hour | In every minute | 0 |
| Traffic from Redis for this key | 360 MB per second | 8.64 MB per second |
| Oldest page a user can see, normal case | 60 s | 65 s: 60, plus 4 for the build, plus 1 local |
| Redis stopped for 5 minutes | Shop down | Shop works with old pages |

The last line was the most important one for the owner. It was tested by really stopping Redis on the test system.

## 7. The report

> **Cause:** when the key of the home page ended, every request built the page itself. 200 equal queries blocked the database.
> **Proof:** errors start in the second when the TTL is 0, and the database shows 200 times the same query.
> **Done:** one process renews the page early, others show the old one. Live since 16:20. No errors in the 24 hours after.
> **Not done:** the cluster. 40% of the memory is used, so there is no reason for it.
> **Not checked:** the product pages use the same pattern with `EX 60`. None of them is popular enough today. The next campaign can change that.

## What to notice

- The rhythm was the clue. An error with the same rhythm as an expiry is almost never a lack of size.
- Random expiry would not have helped, because there was only one key.
- The quick repair came first, and was clearly called that.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
