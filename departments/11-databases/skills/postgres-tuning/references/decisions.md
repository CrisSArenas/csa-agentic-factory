# Decisions in PostgreSQL tuning

## Which index?

| The query | Index | Note |
|---|---|---|
| `=`, `<`, `>`, `BETWEEN`, `ORDER BY` | B-tree | Right for nine of ten cases. This share is a rule of thumb |
| `jsonb @>`, arrays, text search | GIN | Slow to write, good to read |
| `LIKE '%word%'`, similar words | GIN with `pg_trgm` | Needs at least three letters |
| Ranges, overlap, "nearest" | GiST | |
| A huge table that only grows, filtered by time | BRIN | Tiny. Works only if the rows lie in this order on disk |
| Nearest vectors | HNSW from pgvector | See `vector-search` |

### The order of the columns

1. Columns with `=` first
2. Then the column for the range or the order. Only **one** range column works fully
3. Columns that are only returned: into `INCLUDE`

Example: `where tenant_id = 7 and status = 'open' order by created_at desc limit 20` gets `(tenant_id, status, created_at)`. This index finds the 20 rows at once, in the right order, with nothing to sort.

An index on `(a, b)` also serves queries for `a` alone. For `b` alone it is weak. From version 18 on, it can skip over the values of `a`, which helps only if `a` has few different values.

### Smaller and better

| Idea | When |
|---|---|
| Partial: `WHERE status = 'open'` | The query always has this condition, and it fits a small part |
| On an expression: `(lower(email))` | The query must use exactly the same expression |
| Covering: `INCLUDE (total)` | It is read very often, and changes rarely |

### Do I want this index at all?

- What does it cost? Each insert, and each update of an indexed column, writes to it. It also needs memory and backup.
- Does a similar one exist? Often it is better to extend the old one than to add a new one.
- Does it help one report a month? Then a replica may be the better place.

## Statistics

| Situation | Choice |
|---|---|
| After a large load or a major upgrade | `ANALYZE` by hand, at once. From version 18 on, `pg_upgrade` keeps the normal statistics |
| One column with strange values | `SET STATISTICS 500` to `1000` for this column. The default is 100 |
| Columns that depend on each other | `CREATE STATISTICS` |
| "More for everything" | No. Planning gets slower for all queries |

## Settings that matter

| Setting | Built-in default | Think about |
|---|---|---|
| `shared_buffers` | 128 MB | About a quarter of the memory is the usual start. Needs a restart |
| `effective_cache_size` | 4 GB | An estimate of all cache together, often half to three quarters of the memory. It reserves nothing |
| `random_page_cost` | 4 | 1.1 to 2 on SSD and cloud disks |
| `work_mem` | 4 MB | Small for the server, larger for a role or transaction |
| `default_statistics_target` | 100 | Keep it. Change single columns |
| `jit` | on up to version 18, **off** from 19 | If short queries show much JIT time in the plan, switch it off |
| `track_io_timing` | off | Shows the time of reading in plans and views. Test the small extra cost |

**Calculate `work_mem` before you raise it:** connections that work at the same time x sorts and hashes for each x `work_mem`. 50 x 3 x 64 MB = 9.4 GB. Does that fit beside `shared_buffers`?

Change one setting at a time. Write down the old value, the reason and the date.

## Partitions: yes or no?

| Good reasons | Bad reasons |
|---|---|
| Old data is thrown away month by month. Dropping a partition takes a moment | "The table is big" |
| Almost every query filters on the partition column | Queries search by other columns. Then each one looks into all partitions |
| Vacuum cannot finish on one huge table | "It will be faster". A B-tree needs only a few steps, even with a billion rows |

Know before: the partition column must be part of the primary key. Many thousand partitions make planning slow and need memory. Moving a table in use is a project. See `schema-change`.

## Bloat: repair or leave it?

Some free space is normal. Act when script 5 shows that most of the table or index is empty **and** queries read much more than they should.

| Choice | Blocks others? |
|---|---|
| `REINDEX INDEX CONCURRENTLY` | No. For indexes, this is almost always enough |
| `REPACK (CONCURRENTLY)`, from version 19 on | No, except for a short moment |
| `VACUUM FULL` | **Yes**, all reading and writing, for the whole time |

And then ask why it happened. Usually vacuum could not keep up, or an old transaction was open. See `postgres-operations`.

## Another plan by force?

Version 19 has the extension `pg_plan_advice`. Before you force a plan, repair the statistics. A forced plan is right today, and wrong when the data changes. If you must, write down the date to look at it again.

## Checked

Checked on 2026-12-31, for versions 14 to 19: [EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html), [query settings](https://www.postgresql.org/docs/current/runtime-config-query.html), [memory settings](https://www.postgresql.org/docs/current/runtime-config-resource.html), [index types](https://www.postgresql.org/docs/current/indexes-types.html), [indexes on several columns](https://www.postgresql.org/docs/current/indexes-multicolumn.html), [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html), [statistics](https://www.postgresql.org/docs/current/sql-createstatistics.html), [prepared statements](https://www.postgresql.org/docs/current/sql-prepare.html), [partitions](https://www.postgresql.org/docs/current/ddl-partitioning.html), [release 18](https://www.postgresql.org/docs/release/18.0/), [release 19](https://www.postgresql.org/docs/release/19.0/).

Quarter of the memory, 1.1 to 2, and half to three quarters are common starting values, and not official limits.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
