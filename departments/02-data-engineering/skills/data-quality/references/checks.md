# Checks

Each query gives **bad rows or a number**. Empty or within the limit = good.

## Profile: what is normal?

```sql
SELECT order_date, COUNT(*) AS rows_, COUNT(DISTINCT customer_id) AS customers,
       AVG(CASE WHEN country IS NULL THEN 1.0 ELSE 0 END) AS empty_country,
       MIN(amount_cents) AS lowest, MAX(amount_cents) AS highest, SUM(amount_cents) AS total
FROM orders GROUP BY order_date ORDER BY order_date;
```

Look at it as a curve. Jumps tell stories: ask.

## The six questions

```sql
-- 1 Has it come? Age of the newest row
SELECT MAX(loaded_at) FROM orders;

-- 2 All of it? Against the same weekday
WITH d AS (SELECT order_date, COUNT(*) AS n FROM orders GROUP BY order_date)
SELECT t.n, AVG(p.n) AS usual FROM d t JOIN d p
  ON p.order_date IN (:day_minus_7, :day_minus_14, :day_minus_21, :day_minus_28)
WHERE t.order_date = :day GROUP BY t.n HAVING t.n < 0.7 * AVG(p.n) OR t.n > 1.4 * AVG(p.n);

-- 3 Each only once?
SELECT order_id, COUNT(*) FROM orders GROUP BY order_id HAVING COUNT(*) > 1;

-- 4 Do the connections fit?
SELECT COUNT(*) FROM orders o LEFT JOIN customers c ON c.customer_id = o.customer_id WHERE c.customer_id IS NULL;

-- 5 Possible values?
SELECT * FROM orders WHERE amount_cents < 0 OR ordered_at > CURRENT_TIMESTAMP OR currency NOT IN ('EUR','CLP','USD');

-- 6 Does the sum fit to the source?
SELECT s.total - o.total AS difference FROM source_totals s
JOIN (SELECT order_date, SUM(amount_cents) AS total FROM orders GROUP BY order_date) o USING (order_date)
WHERE s.total <> o.total;
```

Careful with 2: if the day is **completely** missing, this query gives nothing, and looks good. So question 1 must stand beside it.

## More, where it is worth it

| Fault | Check |
|---|---|
| New or lost kind | List of values today against the last 30 days |
| Share moves silently | Share of each kind, more than N points away from usual |
| Unit has changed (cents, euros) | The middle value, factor 10 or 100 |
| Columns exchanged | Form: postcode looks like a postcode |
| Rules between columns | `sent_at >= ordered_at`, lines = sum of the order |
| Old values stand still | Number of changes for each day |

## Tools

A table of results and SQL is enough to begin. Ready ones: dbt tests, Great Expectations, Soda, Dataplex, Databricks expectations, Snowflake data metric functions. The tool is not the difficult part, the questions are.

```
results: run_id | table | check | day | value | limit | state | owner
```

With it you can see later which checks help.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
