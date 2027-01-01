# Example: "Revenue in May"

*Made up. The arithmetic is real.*

## 1. Three numbers

| Report of | Revenue in May |
|---|---|
| Sales | 1,284,300 |
| Accounting | 1,061,900 |
| Warehouse team | 1,402,750 |

Each one is sure.

## 2. Same order, three times

Instead of discussing: one single order that differs. 88,412: three articles, paid in two parts, one article sent back.

| | |
|---|---|
| Lines | 50.00 + 30.00 + 20.00 = 100.00, with 20% tax in it |
| Shipping | 5.00 |
| Paid | 60.00 by voucher, 45.00 by card |
| Returned on 3 June | 20.00 |

| Report | Counts |
|---|---|
| Sales | 105.00: with tax, with shipping, without returns |
| Accounting | (105 - 20) / 1.2 = 70.83, as in the law |
| Warehouse | **210.00** |

210? 105 x 2. Two payments. The join of orders with payments multiplies.

## 3. What is one row?

```sql
-- warehouse team
SELECT SUM(o.total_cents) FROM orders o JOIN payments p ON p.order_id = o.order_id;
```

Orders with two payments: 9.2%. 1,284,300 x 0.092 = 118,156. The difference is 1,402,750 - 1,284,300 = 118,450. Nearly. The rest: 294. Two orders with three payments. Now it fits exactly.

So one is a **fault**, and the two others are different **definitions**.

## 4. Model

| Table | One row is ... |
|---|---|
| `order_lines` | one line of an order |
| `shipments_fees` | one shipping fee of an order |
| `payments` | one payment |
| `returns` | one returned line |
| `customers`, `articles`, `calendar` | |

Key of `order_lines`: (order, line). Proven? 11 doubles in 2.1 million. From a night in March when the load ran twice. Removed, and a check for it.

Tax rate and net stand **at the line**, as they were on this day. In 2020, rates had changed.

## 5. Shared numbers, decided by the head of finance

| Name | Definition | May |
|---|---|---|
| `gross_sales` | Lines + shipping, with tax, by day of order | 1,284,300 |
| `net_revenue` | Lines + shipping - returns, without tax, by day of order | 1,061,900 |
| `cash_in` | Payments, by day of payment | |

Accounting had 1,061,900. Ours gave at first 1,058,400. Why? Returns in June of orders in May: belong to May or June? Accounting books them in June. Then it fits: 1,061,900.

Written into the description of the number: "Return counts on the day on which it arrives."

## 6. The question from the beginning

```sql
SELECT SUM(net_cents) / 100.0 FROM revenue_daily WHERE day BETWEEN '2026-05-01' AND '2026-05-31';
```

One line. And "first bought in May" too, because `first_ordered_on` stands at the customer.

## 7. After

- Three reports now ask `revenue_daily`. Sales shows both numbers, side by side, with names
- The warehouse team had planned people by its number: 9% too many, for a year
- Check each day: number of rows after each join equals the number before

## What to notice

- One order on a sheet of paper solved what three meetings could not.
- One fault, two definitions. Only the first one is repaired, the second ones get names.
- "Nearly fits" (294) was followed to the end.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
