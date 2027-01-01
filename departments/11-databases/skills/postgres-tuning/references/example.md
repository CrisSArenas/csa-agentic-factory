# Example: the order list needs 9 seconds

*Made up, with shortened plans. The arithmetic is real.*

## 1. What matters?

Support says: "The order list of some customers takes 9 seconds." Script 1 shows one query with 61% of the whole time:

| percent_of_time | calls | mean_ms | spread_ms | rows_per_call | blocks_per_call |
|---|---|---|---|---|---|
| 61.0 | 84,000 | 310 | 1,450 | 20 | 21,000 |

It returns 20 rows and touches 21,000 blocks. That is 164 MB for one page. And the spread is much larger than the mean: for some it is fast, and for others terrible. So we ask for a **slow** customer.

## 2. The plan

```sql
select id, total, created_at from orders
where customer_id = 4711 and status = 'open'
order by created_at desc limit 20;
```

```
Limit  (actual time=9120.4..9120.5 rows=20 loops=1)
  Buffers: shared hit=188400 read=402100
  ->  Index Scan Backward using orders_created_at_idx on orders
        (cost=0.57..51200 rows=1900) (actual time=812.1..9120.3 rows=20 loops=1)
        Filter: ((customer_id = 4711) AND (status = 'open'))
        Rows Removed by Filter: 7416300
```

## 3. Reading it

| Question | Answer |
|---|---|
| Estimate wrong? | 1,900 open orders were expected, and there are 1,750. That is fine |
| Much thrown away? | **Yes.** 7.4 million rows were read for 20 |
| Why this way? | The planner walks backwards along the date, and expects to meet an open order of this customer soon. But this customer ordered two years ago, and not lately |

So it is neither a missing statistic nor a slow disk. It is the trap of `ORDER BY` with `LIMIT`.

## 4. First idea, and why we dropped it

"There is already an index on `customer_id`. Let's make it use that one." We wrote `order by created_at + interval '0'`, which hides the date index from the planner:

```
Sort  (actual time=611.9..611.9 rows=20)
  ->  Bitmap Heap Scan on orders (actual rows=1750)
        Rows Removed by Filter: 96400
```

9 seconds became 0.6. Better, but it still reads 98,150 orders of this customer, and the strange condition would confuse the next person. We did not take it.

## 5. The right index

Equal columns first, then the order:

```sql
create index concurrently orders_customer_open_idx
  on orders (customer_id, created_at desc) where status = 'open';
```

`status` is not a column of the index, because the query always asks for `open`. Only 2% of the 90 million orders are open. So the index has 1.8 million entries, and not 90 million.

```
Limit  (actual time=0.05..0.11 rows=20 loops=1)
  Buffers: shared hit=24
  ->  Index Scan using orders_customer_open_idx on orders (actual rows=20 loops=1)
        Index Cond: (customer_id = 4711)
```

## 6. Three customers, not one

| Customer | Before | After | Blocks before | Blocks after |
|---|---|---|---|---|
| 4711, old orders | 9,120 ms | 0.11 ms | 590,500 | 24 |
| 88, orders every day | 3 ms | 0.10 ms | 410 | 24 |
| 905, no open order | 41,000 ms | 0.03 ms | 2,610,000 | 4 |

Customer 905 was the worst: it read until the end of the table, because there was nothing to find. Nobody had reported it. They had simply given up.

## 7. Into production

- `lock_timeout` of 3 seconds, a quiet hour, and a yes from the owner
- The build took 6 minutes. Script 3, part A: no invalid index
- The old index on `created_at` stays. Two reports use it

## 8. One day later

| | Before | After |
|---|---|---|
| Mean time | 310 ms | 0.2 ms |
| Share of all time | 61% | below 1% |
| Blocks per call | 21,000 | 23 |
| Time for one insert | 0.41 ms | 0.43 ms |

## What to notice

- The average said 310 ms. The story was in the spread.
- There was no wrong setting and no wrong statistic. The planner made a reasonable bet and lost it.
- The value with **no** result was the slowest one. Always test it.
- The price was measured too: each insert costs 0.02 ms more.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
