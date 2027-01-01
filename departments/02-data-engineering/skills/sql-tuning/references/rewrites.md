# Patterns, and indexes

## Written so that no index helps

| Slow | Better |
|---|---|
| `WHERE date(created_at) = '2026-05-04'` | `WHERE created_at >= '2026-05-04' AND created_at < '2026-05-05'` |
| `WHERE lower(email) = 'a@b.c'` | Index on `lower(email)`, or store it small |
| `WHERE amount / 100 > 50` | `WHERE amount > 5000` |
| `WHERE name LIKE '%shoe%'` | Full text, trigram |
| `WHERE id = '417'` with another type | Same type. MySQL turns the **column** |
| `WHERE a = 1 OR b = 2` | Two queries with `UNION ALL`, without doubles |
| `NOT IN (SELECT x ...)` | `NOT EXISTS`. Also right with empty values |

## Too much work

| Slow | Better |
|---|---|
| For each of 300 rows one query | One with `WHERE id = ANY(...)`, or a join |
| `OFFSET 100000` | `WHERE (created_at, id) < (:last_time, :last_id) ORDER BY ... LIMIT 50` |
| `COUNT(*)` for the number of pages | "More" instead of "page 1 of 8,412". Or an estimate |
| Joined, then `DISTINCT` | `EXISTS` |
| Joined, then summed | First sum, then join |
| The same part five times in a CTE | Once, stored in between |
| All rows, and the program filters | Filter in SQL |
| Newest for each customer | `DISTINCT ON`, `ROW_NUMBER()`, or `LATERAL ... LIMIT 1` with an index |

## Index

Order of columns: first what is asked with **=**, then the range or the sorting.

```sql
-- WHERE customer_id = ? AND status = 'open' ORDER BY created_at DESC LIMIT 20
CREATE INDEX CONCURRENTLY orders_open_by_customer
ON orders (customer_id, created_at DESC) WHERE status = 'open';
```

- An index `(a, b)` also helps for `a` alone, and not for `b` alone. So `(a)` beside it is mostly superfluous
- Partial: only the 2% that are asked for. Small, quick
- `INCLUDE (amount)`: table is not needed
- Little different values (`is_active`): an index alone helps little

**Which are not needed?**

```sql
SELECT relname, indexrelname, idx_scan, pg_size_pretty(pg_relation_size(indexrelid))
FROM pg_stat_user_indexes WHERE idx_scan = 0 ORDER BY pg_relation_size(indexrelid) DESC;
```

Careful: unique ones protect data, even if nobody reads them. And look at the copies too: there it may be used.

## Calculating before

A table with sums by day instead of 400 million rows for each click. Price: it is older, and it must be calculated. Only if the query is asked much more often than the data change.

## Cost in the warehouse

Filter on the partition, only needed columns, not `SELECT *`, small preview with `LIMIT` does **not** save bytes in BigQuery. Materialize what is calculated twelve times a day.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
