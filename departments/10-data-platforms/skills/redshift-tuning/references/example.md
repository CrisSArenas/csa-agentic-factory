# Example: the cluster that did not need eight nodes

*The company and the numbers are made up. The arithmetic is real.*

## The request

> "The hourly sales report takes 14 minutes. Please resize from 4 to 8 nodes, it has to be faster by Monday."

## 1. What "slow" means

One query, each hour, 24 times a day. Three weeks ago it needed 4 minutes. The number to improve: 14 minutes for the report. It is a provisioned cluster with 4 nodes and 16 slices.

## 2. Waiting or working?

`scripts/1_where_time_goes.sql`, typical hour:

| Queue | Lock | Planning and compiling | Execution |
|---|---|---|---|
| 0.2 min | 0 | 0.1 min | 21.5 min |

Nobody waits. So this is not a problem of many users, and concurrency scaling would not help.

## 3. Inside the query

`explain` shows two things:

```
XN Hash Join DS_DIST_INNER      orders with order_lines
XN Hash Join DS_BCAST_INNER     with customers (1.2 million rows, after filter 90,000)
```

The broadcast of 90,000 small rows is harmless. The first line is not, since `orders` is large and is sent through the network each hour.

`scripts/4_one_query.sql`:

| Step | Seconds | Rows out | data_skewness | time_skewness |
|---|---|---|---|---|
| scan, distribute `orders` | 590 | 240,000,000 | 81 | 88 |
| hashjoin | 170 | 620,000,000 | 9 | 11 |
| aggregate | 41 | 18,000 | 4 | 6 |

Most of the time one slice works, and 15 wait.

## 4. Why?

`scripts/3_tables.sql`: `orders` is distributed by `customer_id`, `skew_rows` = 8.19.

| customer_id | Share of orders |
|---|---|
| 0 | 31.0% |
| 88121 | 0.1% |
| 40377 | 0.1% |

Customer 0 is "guest". Three weeks ago, the shop allowed orders without an account. The calculation fits:

```
Guest orders:          240,000,000 x 31%  =  74,400,000   all on one slice
Other orders:          165,600,000 / 16   =  10,350,000   on each slice
Fullest slice:         74,400,000 + 10,350,000 = 84,750,000
Fullest / emptiest:    84,750,000 / 10,350,000 = 8.19
```

## 5. What would 8 nodes do?

With 32 slices, the guest orders are still **one value on one slice**:

```
Fullest slice:  74,400,000 + 165,600,000 / 32 = 79,575,000
```

That is 6% less than today. The step that takes most of the time would be about 6% faster, for twice the cluster: 4 nodes x 730 hours = 2,920 more node hours each month. **So this idea is given up**, and the numbers are shown to the person who asked.

## 6. The repair

`orders` and `order_lines` are always joined by `order_id`. That column is different in each order, so the rows spread evenly. `order_lines` already uses it.

| Option | For | Against |
|---|---|---|
| Key `order_id`, sorted by `order_date` | The large join becomes local. No skew | Joins with `customers` by key are not local any more |
| `EVEN` | No skew | The large join still moves data |
| Random numbers for guests | The key stays | Every query must know the trick |

We take the first. In a test schema, with a copy:

```sql
create table test.orders_new                 -- changes: creates a table
  distkey (order_id) sortkey (order_date)
as select * from sales.orders;
analyze test.orders_new;
```

## 7. Test

Second run each time, result cache off, middle of three:

| | Before | After |
|---|---|---|
| Report | 14 min 05 s | 2 min 30 s |
| Large join | `DS_DIST_INNER` | `DS_DIST_NONE` |
| `skew_rows` | 8.19 | 1.01 |
| Rows, and sum of amounts | 240,000,000 and 9,318,442,077.20 | the same |
| Customer lookup, 900 times a day | 4 s | 6 s |

One query becomes slower. 900 x 2 s = 30 minutes a day more, and the report saves 24 x 11.6 = 278 minutes a day. The owner of the lookup was asked, and accepts 6 seconds.

## 8. In production

With a yes from the owner, on Sunday at 6:00, when no load runs: build the table, compare, and rename both tables in one transaction. Grants and views are checked with a list from before.

**Undo:** the old table stays for 14 days. Renaming back takes one transaction. Orders of the meantime must then be added, and that command is written down and tested.

## 9. After one week

| | Before | After |
|---|---|---|
| Report, normal week | 14 min | 2 min 40 s |
| Execution in a typical hour | 21.5 min | 10 min |
| Nodes | 4 | 4 |

## The report

> **Cause:** orders are distributed by customer. Since guests can order, 31% of all rows are on one slice.
> **Repair:** distribution by order, sorted by date. 14 minutes became less than 3.
> **Not done:** the resize. It would have brought about 6% for that step.
> **Side effect:** the customer lookup needs 6 instead of 4 seconds. Accepted by its owner.
> **Not checked:** the yearly report. Please run it before January.

## What to notice

- "Three weeks ago" was the best hint. Something in the data had changed, not in the query.
- The bigger cluster was not refused by opinion. Two lines of arithmetic did it.
- A repair that makes one thing slower says so, and asks.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
