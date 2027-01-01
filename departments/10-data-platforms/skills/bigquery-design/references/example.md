# Example: a table for 60 million page events a day

*The company and the numbers are made up. The method and the arithmetic are real. GB and TB are decimal here.*

## 1. The request

> "We want to stream our page events to BigQuery. Partitioned by day, please. The dashboard should be fast."

## 2. What we settle first

| Question | Answer |
|---|---|
| Location | `europe-west3`. The contract says Germany, and the orders are there already |
| One row is | One page event from the browser |
| Volume | 60 million a day, about 0.9 KB each: 54 GB a day |
| Kept for | 400 days, confirmed by the owner. That is 21.6 TB |
| Business day | Berlin time, not UTC |
| Duplicates | Up to 0.1% are fine for the dashboard. Money is not calculated from it |

**The real questions,** from one week of the old system:

| | Filter | Columns | Runs a day |
|---|---|---|---|
| Q1 dashboard | 7 days, one page type | 12% of the bytes | 300 |
| Q2 support | 30 days, one customer | 20% of the bytes | 20 |

## 3. Partition by day?

54 GB for each day is well above 10 GB, and 400 partitions are far below 10,000. Yes. We store `event_date` in Berlin time, so the report and the partition mean the same day.

With partitions only, each run reads:

- Q1: 7 x 54 GB x 12% = 45.4 GB
- Q2: 30 x 54 GB x 20% = 324 GB

That makes 300 x 45.4 + 20 x 324 = 13,620 + 6,480 = **20,100 GB a day**.

## 4. Which cluster order?

We load three days into two test tables, and measure the billed bytes. Then we scale to the full range.

| Order | Q1, one run | Q2, one run | Sum for one day |
|---|---|---|---|
| `page_type, customer_id` | 6.1 GB | 324 GB (no help) | 300 x 6.1 + 20 x 324 = 8,310 GB |
| `customer_id, page_type` | 45.4 GB (no help) | 0.9 GB | 300 x 45.4 + 20 x 0.9 = 13,638 GB |

The first one looks like the winner. But neither is good, because the two questions want opposite things. So we look at Q1 again: it is always the same sum, by day, page type and country. It does not need the events at all.

```sql
create materialized view shop.events_by_day
partition by event_date
cluster by page_type
as
select event_date, page_type, country, count(*) as events
from shop.events
group by event_date, page_type, country;
```

Now `events` can be sorted for Q2 alone. Measured for one full day with the real stream:

| | GB a day |
|---|---|
| Q1, 300 runs, sums plus the newest rows | 60 |
| Refresh of the materialized view | 41 |
| Q2, 20 runs x 0.9 GB | 18 |
| **Sum** | **119** |

From 20,100 to 119. Most of it came from the question "does the dashboard need the events?", and not from tuning.

**Why is the view partitioned too?** Customers can ask for deletion. A delete in `events` makes the stored sums useless for the changed part. With partitions, that is a few days. Without them, it is all 400.

## 5. How the events arrive

The default stream of the Storage Write API. It is simpler, and 0.1% duplicates are accepted. For one day we count: 60,000,012 rows, 60,000,000 different `event_id`. That is 12 duplicates, far below the limit. **We write down** that nobody may calculate money from this table.

## 6. Who sees what

- `web-analytics` reads the materialized view. Nobody there needs single customers.
- `support` reads `events`.
- `customer_ip` is not loaded at all. Nobody could name a use for it.

A test account of `web-analytics` asks for `shop.events`, and is refused. Good.

**A detail we almost missed:** the materialized view reads its base with the rights of the person who asks. So `web-analytics` was refused there too. Repair: the view lives in its own dataset, and is an authorized view on `shop`.

## 7. The result for the owner

> **Built:** `shop.events` (400 days, one partition a day, sorted by customer) and `reporting.events_by_day`.
> **Proof:** Q1 and Q2 together read 119 GB a day instead of 20,100 GB. A filter on the date is required.
> **Duplicates:** 12 in 60 million. Do not use the table for money.
> **Expiration:** events older than 400 days are deleted automatically. You confirmed this on 3 March.
> **Not tested:** a day with much more traffic, such as a sale.
> **Undo:** the old system keeps running until 30 April.

## What to notice

- The request said "partitioned by day". That was right, and saved far less than the second question did.
- The best cluster order was wrong as long as both questions used the same table.
- The refused user was tested, and the test found a real mistake in our own design.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
