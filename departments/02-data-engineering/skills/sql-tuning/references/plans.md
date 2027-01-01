# Reading plans

## Which query?

```sql
-- PostgreSQL, extension pg_stat_statements
SELECT calls, round(total_exec_time / 1000) AS total_s, round(mean_exec_time) AS mean_ms,
       shared_blks_read + shared_blks_hit AS blocks, left(query, 90) AS query
FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 10;
```

MySQL: `sys.statement_analysis`. SQL Server: Query Store. Oracle: AWR or `v$sql`. Warehouses: history of queries, by bytes or credits.

## Getting the plan

| | |
|---|---|
| PostgreSQL | `EXPLAIN (ANALYZE, BUFFERS) SELECT ...` |
| MySQL | `EXPLAIN ANALYZE SELECT ...` |
| SQL Server | "Actual execution plan", `SET STATISTICS IO ON` |
| Changing queries | `BEGIN; EXPLAIN ANALYZE UPDATE ...; ROLLBACK;` Locks stay until then |

## How to read

```
Nested Loop  (cost=0.43..812 rows=12 width=40) (actual time=0.1..9120 rows=184000 loops=1)
  -> Seq Scan on orders o  (rows=12) (actual time=0.05..310 rows=184000 loops=1)
       Filter: lower(status) = 'open'      Rows Removed by Filter: 4816000
  -> Index Scan using customers_pkey on customers c  (actual time=0.04..0.045 rows=1 loops=184000)
```

1. **Expected 12, came 184,000.** Here begins the trouble. With 12, a loop is right. With 184,000 it is not
2. `loops=184000`: time is for **one** loop. 0.045 ms x 184,000 = 8.3 s
3. `Rows Removed by Filter: 4,816,000`: read and thrown away

## Words

| Word | Means | Good if |
|---|---|---|
| Seq Scan / Full Scan | Reads everything | Small table, or most rows are needed |
| Index Scan | Jumps for each row | Few rows |
| Index Only Scan | Does not need the table | |
| Bitmap Scan | Collects places, then reads in order | Middle amounts |
| Nested Loop | For each row on the left, look on the right | Few on the left, index on the right |
| Hash Join | One into memory, the other passes by | Many, without order |
| Merge Join | Both sorted | Already sorted |
| Sort ... Disk | Does not fit into memory | Never nice |
| Batches: 16 | Hash does not fit | |

## Warehouses

Other questions: how many partitions or bytes were read out of how many? Is the filter on the partition or cluster column used? Does something spill to disk? Is one part much larger than the others (skew)? Is the same large thing read three times?

## Look at the distance

Where estimate and truth are far apart, all decisions above are guesswork. Repair this first: statistics (`ANALYZE`), columns that hang together (`CREATE STATISTICS`), functions around columns, old numbers after a large load.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
