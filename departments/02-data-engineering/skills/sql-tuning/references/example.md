# Example: an order list with 9 seconds

*Made up. The arithmetic is real.*

## 1. Right one?

"The list of open orders is slow." List of the top ten in the database:

| # | Query | Calls a day | Middle | Sum |
|---|---|---|---|---|
| 1 | `SELECT * FROM settings WHERE key = $1` | 3.1 million | 1.4 ms | 72 min |
| 2 | Open orders | 410 | 9,120 ms | 62 min |

Number 1 has more sum, and nobody complains. Written down for later. (It was: no index on 40 rows, asked 212 times for each page. Kept in memory for a minute: gone.)

## 2. Baseline

Real shop, real user. 184,000 rows are found, 50 are shown. 9,120 ms, 601,000 blocks. Result of page 1 stored.

## 3. Plan

The one from [plans](plans.md). Three finds:

- Expected 12, came 184,000
- 4,816,000 rows read and thrown away
- 184,000 times into `customers`, for 50 names

Why expected 12? `lower(status) = 'open'`. For a function around a column, the database has no statistics, and guesses. Why `lower`? In 2021, somebody had written "Open". Now: `SELECT status, COUNT(*)`: 11 rows with a capital letter.

And why 184,000 open orders in a shop with 900 a day? 184,000 / 900 = 204 days. Asked: orders that were picked up in the store are never closed. **That** is a fault in the business, 168,000 rows of it.

## 4. Less work

| Step | ms | Blocks |
|---|---|---|
| Before | 9,120 | 601,000 |
| 11 rows corrected, `CHECK` for small letters, `status = 'open'` | 8,940 | 601,000 |
| First 50 orders, **then** customers | 640 | 49,000 |
| Index `(created_at DESC) WHERE status = 'open'` | 3 | 210 |

Second step hardly helped for time. But the estimate was right now (183,400), and without that the planner would have ignored the later index.

```sql
SELECT o.order_id, o.created_at, c.name
FROM (SELECT order_id, created_at, customer_id FROM orders
      WHERE status = 'open' ORDER BY created_at DESC, order_id DESC LIMIT 50) o
JOIN customers c USING (customer_id)
ORDER BY o.created_at DESC, o.order_id DESC;
```

## 5. Same result?

`EXCEPT ALL` in both directions: **2 rows** different. Same `created_at` to the second, order was chance before. Therefore `order_id` was added. Then: compared with the old query, also with `order_id`: empty.

Inner `JOIN` instead of `LEFT`? Orders without a customer: 0, foreign key guarantees it.

## 6. What does it cost?

Index 9 MB. Inserting: 0.21 -> 0.23 ms. There was an old index only on `status`: not used for 400 days, 110 MB. Deleted after two weeks.

## 7. And the 168,000?

Fault given to the business: picking up in the store now closes the order. Old ones closed with a `backfill`. Open: 16,000. That is still 18 days. Ask again.

## 8. After a day

Number 2 is at place 61. 410 calls x 3 ms = 1.2 seconds a day.

## What to notice

- 99.97% of the work was for rows that nobody saw: 50 of 184,000.
- The wrong estimate had a reason from 2021.
- The number itself was strange. 204 days of open orders is no matter of SQL.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
