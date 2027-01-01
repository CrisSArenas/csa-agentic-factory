# Redshift failures: sign, cause, proof, repair

Queries only read, unless it says **changes**. Times in `sys_` views are in microseconds.

## A. It waits, and does not work

### Queue

- **Sign:** `queue_time` is a large part of `elapsed_time`, at certain hours.
- **Prove:** `scripts/1_where_time_goes.sql`. Then look at what ran in that hour: `scripts/2_expensive_queries.sql` with a shorter period.
- **Cause and repair:**

| Cause | Repair |
|---|---|
| One huge query takes all memory | Repair that query. Then a monitoring rule |
| Loads run at 9:00, when people arrive | Move the load, or lower its priority |
| Manual queues with fixed shares: one is full, one is empty | Automatic workload management. Switching needs a reboot |
| Really many healthy queries | Concurrency scaling, or separate compute |

### Locks

- **Sign:** a query hangs, uses no processor, and the same query is fast at night. `lock_wait_time` is high.
- **Prove:**

```sql
select pid, txn_owner, txn_start, lock_mode, relation, granted
from svv_transactions
where lockable_object_type = 'relation'
order by granted desc, txn_start;
```

  The oldest transaction that **has** the lock (`granted = t`) on the same table is the cause. Often it is a person whose tool has opened a transaction and went to lunch, or an `alter table`.
- **Repair:** ask the owner to commit. Ending the session with `pg_terminate_backend(pid)` **changes** things: the work is rolled back, and that can also take long.
- **Prevent:** a session timeout for people, short transactions in jobs, and no `alter table` in busy hours.
- **On Serverless** an open transaction also costs money, because capacity is used until it ends.

### It is slow only the first time

- **Cause:** Redshift compiles code for a new kind of query, or after an update.
- **Repair:** nothing. Measure the second run. If each run is "the first", a tool builds a new query text each time. Use parameters.

## B. Data travels

### `DS_BCAST_INNER` or `DS_DIST_BOTH` on large tables

- **Cause:** the tables are not distributed by the join column.
- **Prove:** the plan names the join and the tables. Check their rows **after** filters. To broadcast 5,000 rows is fine, and not a finding.
- **Repair, changes:** the same distribution key for the one join that matters. Or `ALL` for a middle-sized dimension that changes rarely.
- **Trap:** different types of the join columns, for example text against number. Then even the same key does not help.

### One slice does all the work

- **Sign:** `time_skewness` near 100. In the console, one slice is busy and the others are idle.
- **Cause:** the distribution key has one value that is very frequent: null, 0, "guest", one giant customer.
- **Prove:**

```sql
select customer_id, count(*) as n,
       round(100.0 * count(*) / sum(count(*)) over (), 1) as percent
from sales.orders
group by 1 order by 2 desc limit 5;
```

- **Repair, changes:** another key. Or keep the key, and give empty values a spread-out replacement in the load. More nodes do not split one value.

## C. It reads too much

| Sign | Cause | Repair |
|---|---|---|
| `is_rrscan` is false although you filter by date | A function around the column, or the date is not the first sort column | Filter on the plain column. Or change the sort key |
| The filter helps in old months, not in new ones | New rows are not sorted yet | Look at `vacuum_sort_benefit`. If it is high: `vacuum sort only` for that table (**changes**) |
| `unsorted` is 80%, `vacuum_sort_benefit` is 3% | **Trap.** It looks terrible, and nobody notices it | Leave it |
| Table is much larger than its rows | Deleted rows, or columns without compression | `deleted_percent` in script 3. Then `encode auto` |
| `select *` by a tool | Columns are stored apart, and each one costs | List the columns |

## D. Statistics and plans

- **Sign:** the plan expects 1,000 rows, and 40 million come. Or a nested loop appears from one day to the next.
- **Cause:** a table was loaded and read at once, before the automatic `analyze` came.
- **Repair:** `analyze schema.table;` as a step of the load job. It is skipped if little changed (default: below 10%).
- **External tables** have no statistics of their own. Set `numRows`.

## E. Memory and disk

| Sign | Cause | Repair |
|---|---|---|
| `spilled_block_local_disk` or `..._remote_disk` is high for one query | Large hash or sort | Filter and group earlier, fewer columns, shorter `varchar` in temporary tables |
| Spilling in all queries since the quarter began | The data grew | This is a true case for more capacity |
| `delete` of old months takes hours, and then vacuum too | Row by row is the wrong tool | One table for each period with a view, or move old data to S3. `truncate` frees space at once |

## F. Loads

| Sign | Cause | Repair |
|---|---|---|
| One `copy` uses one slice | One large gzip or JSON file cannot be split | Files of equal size, 1 MB to 1 GB compressed, their number a multiple of the slices. Or Parquet |
| Many `copy` into one table at the same time are slow | They run one after another | One `copy` with a prefix or a manifest |
| `Found multiple matches to update the same tuple` | `merge` with twins in the source | One row per key first. Keys are not enforced |
| The same file twice | `copy` keeps no memory by itself | Load into a staging table, then `merge`. Or an automatic copy job, which remembers files |
| Rejected rows | Type or length | `sys_load_error_detail` names file, line and column |

## G. Automation does not help

| Sign | Cause | Repair |
|---|---|---|
| Proposals exist, and nothing happens | Keys were set by hand, or `auto_eligible` is `f` | Decide yourself. Test on a copy |
| `Abort:This table is not AUTO.` | The same | `alter diststyle auto`, if you want the automation |
| Statistics and sorting are late | The cluster is never quiet | Extra compute for automation, with a usage limit, or a window |
| A strange key was chosen | Another warehouse reads the table in another way | Exclude that one |

## H. Changes that surprise

- `alter table` locks the table. Changing keys moves all its data, and does not run together with `vacuum`. Interleaved tables cannot change their distribution.
- An elastic resize makes the cluster unavailable for a few minutes, and can drop queries. It does not sort tables. Resize of a producer stops its readers too.
- Moving to Serverless turns interleaved keys into compound keys.
- Python functions inside Redshift lose support after 30 June 2026, in steps. Look for them before you blame a version: `select proname from pg_proc p join pg_language l on l.oid = p.prolang where l.lanname = 'plpythonu';`
- System views keep about a week. Before a change, save the numbers you want to compare with.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
