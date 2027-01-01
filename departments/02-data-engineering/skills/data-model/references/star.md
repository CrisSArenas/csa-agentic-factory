# Events in the middle, things around them

For analysis, this form is still the best: few joins, easy to understand, quick in each warehouse.

```
customers ----+
articles  ----+---- order_lines (one row = one line of an order)
stores    ----+
calendar  ----+
```

## The table in the middle (fact)

- Finest useful level: line of an order, and not the order. One can add up later, and never cut up
- Contains: keys to the things, **numbers that one can add**, time
- Number that cannot be added (price for a piece, percent): store the parts (sum, amount), and calculate it at the end

| Kind | Example | Careful |
|---|---|---|
| Event | Order line, click | |
| State for each day | Stock each evening | Do not add over days. Average or last day |
| Life of a thing | Order: ordered, packed, sent, paid, each with a time | Row is changed |

## The tables around it (dimensions)

Wide and comfortable: customer with country, segment, first order. No chain of five small tables. One line for "unknown" (`customer_id = 0`), so that nothing is lost when joining.

**Calendar**: one row for each day, with week, month, holiday, working day. Each company needs it.

## Joins that multiply

The most frequent fault of all. Before each join ask: **how many rows on the right for one on the left?**

| | After the join |
|---|---|
| Many to one (lines to customers) | As many as before |
| One to many (orders to payments) | More! Sums of orders are then double |
| Many to many | Everything wrong |

Protection:

```sql
-- first bring both to the same level, then join
WITH paid AS (SELECT order_id, SUM(amount_cents) AS paid_cents FROM payments GROUP BY order_id)
SELECT o.order_id, o.total_cents, COALESCE(p.paid_cents, 0) AS paid_cents
FROM orders o LEFT JOIN paid p USING (order_id);
```

And count before and after: `SELECT COUNT(*), COUNT(DISTINCT order_id)`.

Two facts (orders, returns)? Never join them directly. Each one summed up to the same level, then together.

## Layers

| | |
|---|---|
| Raw | As it came, never changed |
| Clean | One table for each thing and event, good names, kinds, no doubles |
| For use | Star, shared numbers |

People who ask only use the last one. Whoever asks raw tables gets raw numbers.

## For applications

Another goal: each fact **once**, many small changes, rules in the database. Normal form, foreign keys, `CHECK`, unique. And then a copy in the star for analysis, and not reports on the table of the app.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
