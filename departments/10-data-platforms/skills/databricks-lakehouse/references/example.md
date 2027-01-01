# Example: orders from a shop database

*The company and the numbers are made up. The arithmetic is real.*

## The request

> "We need the orders from our shop database in Databricks, in real time, with bronze, silver and gold, partitioned by day."

Four decisions are already inside this sentence. None of them has a reason yet.

## 1. The contract

| Question | Answer after one talk |
|---|---|
| Who reads it, for what? | The stock team, to order goods. They look at 7:00 and at 13:00 |
| How fresh? | One hour old is fine |
| One row is | One order, in its newest state |
| Key and order of changes | `order_id`, and `change_no` from the database log |
| Owner | The group `data-sales` |

"Real time" became "one hour". That changes the cost more than anything that follows.

## 2. The real size

The shop has 41.4 million orders from 5 years. As Delta they need 48 GB. Each day about 1.9 million change events arrive as JSON files.

## 3. The idea we gave up: a partition for each day

Partitions by day were the wish of the team, and they sound natural. So we calculated before we built:

```
5 years                = 1,826 days = 1,826 partitions
48 GB = 49,152 MB      / 1,826      = about 27 MB in each partition
```

The advice is at least 1 GB for each partition, and no partitions at all under 1 TB. We would have built 1,826 very small folders. Updates to old orders would also touch many of them.

**Chosen:** a managed table with `CLUSTER BY AUTO`. The stock team filters by product group, and not by day, as the query history of the old system showed. So the partition would not even have helped.

## 4. The layers

| Table | One row is | Kind | Why it exists |
|---|---|---|---|
| `sales_prod.bronze.order_events` | One change event, as it was sent | Streaming table, Auto Loader | The database log is deleted after 3 days. Without bronze we could never rebuild |
| `sales_prod.silver.orders` | One order, newest state | Streaming table, `AUTO CDC` | Everybody needs the same newest state |
| `sales_prod.silver.order_events_bad` | One event that broke a rule | Streaming table | So that we can name the missing ones |
| Gold | | **Not built** | One view over silver answers the question in 2 seconds |

Because bronze cannot be read again from the source, it gets `pipelines.reset.allowed = false`.

`order_events_checked` is a view in the pipeline: bronze without the rows that break a rule.

```sql
CREATE OR REFRESH STREAMING TABLE silver.orders CLUSTER BY AUTO;

CREATE FLOW orders_changes AS AUTO CDC INTO silver.orders
FROM stream(bronze.order_events_checked)
KEYS (order_id)
APPLY AS DELETE WHEN op = 'DELETE'
SEQUENCE BY change_no
COLUMNS * EXCEPT (op, change_no)
STORED AS SCD TYPE 1;
```

## 5. How often

A run needs about 4 minutes. Each hour: 24 x 4 = 96 minutes a day. Continuous would be 1,440 minutes, which is 15 times as long, for a team that looks twice a day. We run it each hour.

## 6. The proof, in the development catalog

One full day of events:

| Check | Result |
|---|---|
| Events in the files | 1,900,000 |
| Good events | 1,896,400 |
| Bad events in the side table | 3,600, all without `order_id` |
| Sum | 1,900,000. Nothing is lost |
| Orders in the source at 06:00 | 41,380,112 |
| Orders in silver, for the same moment | 41,380,112 |
| Sum of `amount`, source and silver | The same to the cent |
| Second run with the same files | 0 files read, 0 rows changed |
| Same events in a mixed order | The same final table, because `change_no` decides |

On day two the run stopped with `UnknownFieldException`: the shop had added `gift_note`. The job tried again by itself after 2 minutes, and the column was there. We had told the owner before that this would happen one day, so nobody was called.

## 7. The report

> **Works now:** orders, one hour old, in `sales_prod.silver.orders`. One row is one order.
> **Not as asked:** no partitions, no gold table, no real time. Reasons are above. Each one can be added later without a new design.
> **Proof:** 41,380,112 orders on both sides, and a second run changed nothing.
> **Open question for you:** 3,600 events a day have no order number. Who repairs this in the shop?
> **Not tested:** a day with ten times as many orders.
> **Undo:** stop the pipeline. The old export still runs until the end of the month.

## What to notice

- The size and the query history decided the layout, and not a habit from another system.
- A layer was left out, with a reason, and not forgotten.
- The bad rows were counted against the input. "No errors" alone would have hidden 3,600 events.
- The stop on day two was planned. A surprise and a planned stop look the same in the log.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
