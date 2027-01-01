# Signs in a PostgreSQL plan, and what they mean

## A. The row count is wrong

`rows=12` estimated, `rows=480000` actual. The planner then chooses a Nested Loop that is right for 12 and a disaster for 480,000.

| Cause | Prove it | Repair |
|---|---|---|
| Old statistics | Script 2: `changed_percent` is high, or `last_statistics` is long ago | `ANALYZE table`. For large tables, lower `autovacuum_analyze_scale_factor` for this table. The default waits for 10% changed rows, and 10% of a billion is a lot |
| Two columns belong together | The estimate for each condition alone is right, and for both it is much too small. Example: city and postcode | `CREATE STATISTICS ... (dependencies, ndistinct, mcv) ON city, postcode FROM ...`, then `ANALYZE` |
| Few values are very common | `pg_stats.most_common_vals` does not contain the value | Raise the target of this column: `ALTER TABLE ... ALTER COLUMN ... SET STATISTICS 1000`, then `ANALYZE` |
| The number of different values is guessed too low | `n_distinct` in `pg_stats` against a real count | Set it: `ALTER COLUMN ... SET (n_distinct = -0.3)`, then `ANALYZE` |
| A function or expression in the condition | The estimate is always the same round share | Statistics on the expression, or an index on it |
| A temporary table without statistics | No autovacuum for temporary tables | `ANALYZE` it after filling it |

**Trap:** a wrong estimate is harmless when the plan is right anyway. Repair it only if something above it suffers.

## B. Seq Scan on a large table

Ask first how many rows it returns. Then:

| You see | Cause | Repair |
|---|---|---|
| Much `Rows Removed by Filter` | No fitting index | See "which index" in decisions |
| An index exists and is not used | The column is hidden: `lower(email)`, `created_at::date`, `id + 0` | Write the condition for the plain column: `created_at >= '2026-05-01' and created_at < '2026-05-02'`. Or an index on the expression |
| The same | The type does not fit: a `numeric` value against an `integer` column | Send the right type |
| The same | `LIKE '%word%'` | A trigram index (`pg_trgm`), or real text search |
| The same | A large part of the table fits | The planner is right. Return less, or calculate before |
| Only on this server | `random_page_cost` is still 4 on fast disks | Test 1.1 for this session |

## C. Index Scan, and still slow

| You see | Cause | Repair |
|---|---|---|
| `Rows Removed by Filter` **under** an Index Scan | The index finds too many, and the rest is checked in the table | Put the second column into the index |
| `Heap Fetches` is high in an Index Only Scan | The table was not vacuumed, so each row must be checked | Vacuum more often. See `postgres-operations` |
| `Bitmap Heap Scan` with `lossy` blocks | The memory for the bitmap was too small, so whole blocks are checked again | A little more `work_mem` for this query |
| Many blocks for few rows | The rows are spread over the whole table. `correlation` in `pg_stats` near 0 | An index that contains all needed columns (`INCLUDE`) |
| `ORDER BY created_at LIMIT 10` takes minutes | It walks along the date index, and hopes to find 10 that fit soon. They are at the other end | An index with the filter columns first, and then `created_at` |

## D. Nested Loop with many loops

- **Sign:** `loops=380000`. Small time in each loop, and a large sum.
- **Cause 1:** a wrong estimate below. Go to part A.
- **Cause 2:** the inner table has no index on the join column. Script 3, part D shows foreign keys without one.
- **Sign of a repair:** the plan changes to a Hash Join for many rows, and keeps the loop for few.

`Memoize` in the plan is good: it remembers answers for repeated values.

## E. Sorting and hashing on disk

- **Sign:** `Sort Method: external merge  Disk: 812000kB`, or `Hash ... Batches: 32`.
- **First:** why so many rows? A `DISTINCT` that hides a wrong join? Columns nobody needs?
- **Then:** an index that already gives the order. Then there is nothing to sort.
- **Last:** more memory, only for this work: `SET LOCAL work_mem = '256MB'` inside the transaction. Hashes may use twice as much (`hash_mem_multiplier` is 2).

## F. Sometimes fast, sometimes slow

| Rhythm | Cause | Prove |
|---|---|---|
| Depends on the value | One customer has half of all rows | Plans for both values |
| From the sixth run on | The general plan of a prepared statement is worse | `explain (generic_plan)`. Repair for this role: `plan_cache_mode = force_custom_plan` |
| First slow, then fast | Cold cache | `read` against `hit` |
| Slow at the same minute | Something else runs: backup, report, vacuum | `log_lock_waits`, and the activity at that time |
| Slow since yesterday | New statistics led to a new plan, or the data passed a limit | `auto_explain` logs the plan of slow queries. Switch it on before you need it |

## G. The query is fast, and the page is slow

- **Sign:** script 1 shows a tiny query with a huge number of calls.
- **Cause:** the program asks once for the list and then once for each row.
- **Repair:** one query with a join, or `WHERE id = ANY($1)`. No index can repair 800 trips over the network.

## H. Writing is slow

| Cause | Prove | Repair |
|---|---|---|
| Too many indexes | Script 3, parts B and C | Remove the doubled and unused ones, after a look at every standby |
| Updates touch indexed columns | `hot_percent` in script 2 is low | Do not index columns that change all the time. A `fillfactor` of 90 leaves room in the block |
| Deleting a parent is slow | Script 3, part D | Index the foreign key column of the child table |
| Random UUIDs as key | Writes hit all parts of the index | `uuidv7()` from version 18 on is ordered by time |

## I. The plan is good, and nothing helps

Then the work is really that large. Honest choices: a summary table, a materialized view with its own refresh, a smaller question, or another system for analysis. Say it, instead of turning settings for a week.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
