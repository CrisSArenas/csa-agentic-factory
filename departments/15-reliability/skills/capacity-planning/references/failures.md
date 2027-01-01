# How systems fall over

## A. The circle

The most frequent form. One part gets slow -> those in front wait, and repeat -> more load -> slower. In the end, all machines are busy with requests that nobody waits for anymore.

The load goes back to normal, and the system stays down. That is the sign of this circle: **it does not recover by itself**.

**Way out:**

1. Take load away at the entrance: let in 10%. Really
2. Wait until the line is empty. Or throw the old requests away: nobody wants them
3. Up in steps: 10, 25, 50, 100%. At each step, look for two minutes
4. Only then look for the beginning

**Before:** patience shorter than the one in front. Repeat at most once, with growing and random pauses, and never more than 10% additional load. Lines with an end: after N, refuse at once.

## B. All at the same moment

| | Repair |
|---|---|
| A cache runs out for all at 12:00 | Random addition to the time. Only one renews, and the others get the old one |
| After a restart, all caches are empty | Warm up before visitors come. In steps |
| All phones ask at the full hour | A random second for each device |
| 40 jobs at 0:00 | Spread them |
| After an outage, all devices come back | Random pause before connecting again |

## C. It was not the thing that you enlarged

Signs: twice as many machines, and the same throughput. Look for what they **share**: database, one key in a cache, a lock, a queue with one part, a file, a foreign API, NAT ports, the largest customer.

Some get even slower by more: 400 connections fight, where 40 would be quicker.

## D. Not enough, although enough

- 30% processor on average, and one core is at 100%: a program with one thread.
- Free memory, and it dies: limit of the container.
- Half of the machines do nothing: long connections stick to old ones.
- Credits are empty: small machines and disks in the cloud are quick for some time.
- It is enough for the normal day, and not for the day on which one zone is missing.

## E. Test good, reality bad

| Cause |
|---|
| The same 100 products: everything from the cache |
| Empty database |
| No writing, so no locks |
| The test came from inside, without TLS and CDN |
| The old data of ten years were missing |
| Nobody clicks away. In reality, they press F5 when it is slow |
| The closed model: waited politely |

## F. Forecast wrong

- A straight line through a curve. Growth by 8% a month doubles in nine months.
- A jump by one customer.
- The limit was not where it was believed: "500 GB", but the backup needs the same space once more.
- A season. Compare with last year, and not with last month.

## G. Above the limit: what good systems do

1. Refuse early and cheaply: 429 or 503 with `Retry-After`, before the database is asked
2. Important first: paying before recommending, customers before robots
3. Less for each: no pictures of similar products, older numbers, smaller pages
4. Say it honestly: a waiting room with a place in the line

And each of them is a switch that was **tried**.

## Checked

Checked on 2027-01-01: [chains of failures](https://sre.google/sre-book/addressing-cascading-failures/), [patience and repeating](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
