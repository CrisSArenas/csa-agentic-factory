# Tables: AREA

**The five questions it must answer:** 1. ... 2. ... 3. ... 4. ... 5. ...

| Table | One row is one ... | Key | Proven on | Owner | Fresh until |
|---|---|---|---|---|---|
| `orders` | order | `order_id` | DATE, 0 doubles in N rows | | |

| Number | Means exactly | Calculated in | Decided by |
|---|---|---|---|
| Revenue | Paid orders, without tax, minus refunds, by day of payment | `daily_sales` | NAME |

| Column that changes | Do we need the old value? | How |
|---|---|---|
| Address of the customer | Yes, for deliveries | New row with a period |

**Strange cases, tried:** customer without an order, refund, deleted article, same person twice
