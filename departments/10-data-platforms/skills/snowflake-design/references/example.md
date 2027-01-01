# Example: a slow dashboard that did not need clustering

*The company and the numbers are made up. The method and the arithmetic are real.*

## The request

> "The sales dashboard takes 40 seconds. The order table is big. Please add a clustering key on `store_id`, because everybody filters by store."

## 1. The contract

Nobody had written one. After two questions:

```
One row is:   one order line, after returns
Key:          order_id + line_no
Fresh:        60 minutes
Readers:      one dashboard, 40 people, always the last 30 days
Owner:        SALES_DATA_OWNER
```

"Always the last 30 days" is the important line.

## 2. What is there

| Table | Type | Size | Built by |
|---|---|---|---|
| `raw.orders` | permanent | 180 GB | pipe |
| `raw.customers` | permanent | 2 GB | nightly export, appended |
| `published.order_lines` | permanent, retention 7 days | 210 GB | task every hour, `create or replace table` |

Every hour the whole table of 412,000,000 lines is written again.

## 3. Testing the idea

Query profile of the dashboard query:

| Step | Share of time |
|---|---|
| Scan of `order_lines` | 6% |
| Join with `customers` | 81% |
| The rest | 13% |

`partitions_scanned` is 41 of 11,200, so 0.4%. The filter on the date already skips almost everything, because orders arrive in the order of time. A key on `store_id` could improve 6% of the time at best, and would cost credits for each hourly rewrite.

**So the idea is given up.** The problem is the join.

## 4. Why the join is slow

```sql
select count(*) as all_rows, count(distinct customer_id) as customers
from prod_sales.raw.customers;
```

| all_rows | customers |
|---|---|
| 38,600,000 | 1,240,000 |

The export is appended each night. So there are about 31 versions of each customer (38,600,000 / 1,240,000 = 31.1). The table has a primary key on `customer_id`, but Snowflake does not enforce it. The dashboard hides the effect with `select distinct`, and that is where the 40 seconds go.

It is also wrong. `distinct` removes real lines too: two equal products in one order with the same price become one. For November:

| | Lines | Revenue |
|---|---|---|
| Source system | 9,812,400 | 48,210,300 |
| Dashboard | 9,764,100 | 47,985,900 |
| Missing | 48,300 | 224,400 (0.47%) |

Nobody had noticed 0.47%.

## 5. The new design

| Object | Choice | Why |
|---|---|---|
| `cleaned.customers` | Dynamic table, `DOWNSTREAM`, newest version of each customer | One row per key. A single window function can be refreshed in parts |
| `cleaned.order_lines` | Dynamic table, `DOWNSTREAM`, `ADAPTIVE` | Only new lines are worked on |
| `published.order_lines` | Dynamic table, lag 60 minutes, join of both | Carries the promise of the contract |
| Clustering | None | 0.4% of the partitions are read already |
| Type | Transient for both cleaned tables | They can be rebuilt from raw |

```sql
create transient dynamic table prod_sales.cleaned.customers
  target_lag = downstream
  warehouse = transform_wh
  refresh_mode = adaptive
as
select customer_id, customer_name, region, exported_at
from prod_sales.raw.customers
qualify row_number() over (partition by customer_id order by exported_at desc) = 1;
```

The first version had `where exists (select ...)` to leave out test orders. Creating it with `adaptive` failed at once, since subqueries outside `from` cannot be refreshed in parts. With `auto` it would have been created as `FULL`, and we would have paid for that each hour. It is now a join.

## 6. What it costs

On a Small warehouse (2 credits per hour), without idle time:

| | Runs a day | Minutes each | Credits a day |
|---|---|---|---|
| Before: full rewrite | 24 | 9 | 24 x 9 / 60 x 2 = 7.2 |
| After: refresh of the chain | 24 | 1.5 | 24 x 1.5 / 60 x 2 = 1.2 |

Saved: 6.0 credits a day. Storage falls too, because 7 days of hourly copies are no longer kept.

## 7. Proof

| Check | Result |
|---|---|
| Key test on `published.order_lines` | 0 rows |
| November, lines and revenue | 9,812,400 and 48,210,300, same as the source |
| Dashboard query, middle of three runs, cache off | 40 s before, 3 s after |
| `show dynamic tables` | All three `ADAPTIVE`, none `FULL` |
| Reader role on `raw` | Refused |

The old table stays for 14 days. The dashboard reads a view, so going back is one `create or replace view`.

**Not checked:** the years before 2026, because the source system keeps one year only. The owner knows.

## What to notice

- The request named a solution. The contract and the profile named the problem.
- The slow query was a sign of wrong data. Making it fast would have hidden the error for longer.
- Writing the refresh mode down turned a silent cost into an error message on the first day.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
