# Example: an order page from 4.1 to 0.6 seconds

*Made up, to show the way. The shop and the numbers are invented.*

## The complaint

"The page with the orders is unbearable." Ideas in the team: faster framework, larger server, cache.

## Number and goal

The staff opens it about 3,000 times a day. p95 is 4.1 seconds, the middle value is 1.2. Goal of the owner: p95 under 1 second, because then nobody would do something else in between.

Why are both so different? Grouped by user: slow for customers with many orders. Test case therefore: a customer with 400 orders and invented contents.

## The parts

Test case, middle of 10 runs, range 3.9 to 4.3 seconds:

| Part | ms | Share |
|---|---|---|
| Query orders | 180 | 4 % |
| Fetch names of articles | 2,400 | 59 % |
| Ask the parcel service for states | 1,100 | 27 % |
| Send and draw | 320 | 8 % |
| Unknown | 100 | 2 % |
| **Sum** | **4,100** | **100 %** |

The framework is not in the table at all. A server twice as fast would perhaps have halved 180 and 320.

## Change 1: names of articles

400 orders, one query each, 6 ms each: 400 x 6 = 2,400 ms. Now one query for all: 30 ms.

```
before  middle 4.100 s   from 3.900 to 4.300 s   10 runs
after   middle 1.730 s   from 1.680 to 1.820 s   10 runs
change  -57.8 %   faster
```

4,100 - 2,400 + 30 = 1,730. Fits.

## Change 2: parcel service

Now the largest part, with 1,100 of 1,730. Idea 1: cache. Idea 2: show only 25 orders for each page. Nobody looks at 400. The states are only needed for the ones that are visible, and the service can take them in one call.

Result: 1,730 ms become 640 ms.

| Part | ms |
|---|---|
| Query 25 orders | 20 |
| Names | 10 |
| States, one call for 25 | 350 |
| Send and draw | 160 |
| Unknown | 100 |
| **Sum** | **640** |

Goal reached. The proposal to load the states afterwards would have saved another 350 ms. It was **not** built: goal reached, and it would mean one more state of the page to look after.

## Was everything still right?

Comparison of old and new for 30 invented customers: orders, names, states. One difference: with 25 on each page, two orders with the same second sometimes swapped places, and one appeared twice. Repaired by sorting by time **and** number. Without the comparison, this would have become the next complaint.

## Keeping it

- Test: opening the page with 400 orders makes at most 5 queries. This notices the cause, and does not depend on the speed of the machine.
- Alarm: p95 above 1 second for 30 minutes.

## Report

```
Goal:      p95 < 1 s          Case: customer with 400 orders
Before:    4.10 s (3.90-4.30)     After: 0.64 s
Changes:   1. one query instead of 400    2. 25 on each page, states in one call
Results:   compared for 30 customers, one difference found and repaired
Keeping:   test for the number of queries, alarm for p95
Not done:  loading states later. Not needed for the goal
In use:    p95 after one week 0.7 s
```

## What can be learned

- None of the three first ideas was needed.
- The simplest large gain was not to show 400 orders.
- The test counts queries and not milliseconds. So it is never red by chance.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
