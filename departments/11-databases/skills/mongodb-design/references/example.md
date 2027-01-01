# Example: "We need to shard the orders"

*The company and all numbers are made up.*

## 1. The request

> The page "my orders" takes 2 seconds for business customers. We have 1.2 million orders, and the server is full. Please plan the sharding.

One server with 64 GB of memory in a replica set of three. The cache has the default size: (64 - 1) x 50% = 31.5 GB.

## 2. The operations

| Operation | How often | Must be fast? |
|---|---|---|
| List the 20 newest orders of a customer | 300 per second | Yes |
| Add a tracking event to an order | 90 per second | No |
| Show one order with all events | 15 per second | Yes |

## 3. What explain says

For the largest customer, on a copy:

```
find({customerId: 7}).sort({createdAt: -1}).limit(20)
index used:          { customerId: 1 }
nReturned:           20
totalKeysExamined:   6400
totalDocsExamined:   6400
stages:              SORT <- FETCH <- IXSCAN
```

An average order has 38 KB. So one page view reads 6,400 x 38 KB = 243.2 MB to show 20 lines.

Why 38 KB for an order? 3 KB are the order. The rest are about 140 tracking events of 250 bytes each: 140 x 250 = 35 KB. The largest order has 14.2 MB, from a device that sent 56,800 events. At 16 MiB, that order would have stopped working.

## 4. The ideas

| Idea | If true, I would see | Found |
|---|---|---|
| One server is too small for the work | High load also for small customers | No. They need 8 ms |
| The index gives no order | A `SORT` stage | **Yes** |
| The documents are too heavy | Most bytes are events | **Yes:** 35 of 38 KB |

**Sharding was given up here.** With the key `customerId`, all 6,400 orders of this customer would still be on one shard, and the page would read the same 243.2 MB there.

But the worry about memory was right. 1.2 million x 38 KB = 45.6 GB of orders do not fit in a cache of 31.5 GB.

## 5. The new shape

- Collection `orderEvents`, one document for each event, with the index `{ orderId: 1, at: 1 }`
- The order keeps the newest 3 events for the list: 3 x 250 bytes = 0.75 KB. So an order has 3.75 KB
- Index `{ customerId: 1, createdAt: -1 }` in place of `{ customerId: 1 }`

An event is now written with one insert and one update. The update uses `$push` with `$each`, `$sort` and `$slice: -3`. If the update is lost, the list shows an old status for some seconds, and the details are still right. So no transaction is needed. The owner agreed to that in writing.

## 6. The steps, each with a way back

| Step | Way back |
|---|---|
| 1. New index, built at night | Drop it |
| 2. Write new events to both places | Switch off by a setting |
| 3. Copy 168 million old events (1.2 million x 140), in batches, at 20,000 per second: 8,400 seconds, or 2 hours and 20 minutes | Empty the new collection |
| 4. Compare the number of events for each order | Nothing was changed |
| 5. The details page reads from `orderEvents` | Setting back |
| 6. After 14 days: cut the old lists to 3 events | **None.** A backup was restored as a test before this step |

Step 4 found 212 orders with a difference. They had received events during the copy, and the same event was stored twice. The copy now uses the event id as `_id`, so a second insert fails. The second run found 0.

## 7. The result

| | Before | After |
|---|---|---|
| Keys and documents examined, largest customer | 6,400 and 6,400 | 20 and 20 |
| Read for one page | 243.2 MB | 75 KB (20 x 3.75) |
| Slowest 5% of requests | 1,900 ms | 45 ms |
| All orders together | 45.6 GB | 4.5 GB |
| Largest order | 14.2 MB | 4 KB |

## 8. The report

> **Cause:** the index had no sort field, and each order carried all its tracking events.
> **Proof:** explain for the largest customer, and the size of the documents.
> **Done:** new index, events in their own collection, the newest three stay in the order.
> **Not done:** sharding. Look at it again when the events pass 500 GB. Today they have about 42 GB.
> **Not checked:** the nightly export still reads the old list. Its owner has until the 14th day.

## What to notice

- The index alone would have cut 6,400 to 20. But the largest order would still have broken some weeks later.
- The query was tested with the worst customer. The average looked healthy.
- The step without a way back came last, and after a real restore.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
