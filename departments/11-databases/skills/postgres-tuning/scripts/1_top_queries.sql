-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which queries use the most time in total, and which are slow each time?
-- Reads only. Needs: the extension pg_stat_statements, and pg_read_all_stats to see the text.
-- The numbers count since the last reset. Compare two runs to see one period.
select stats_reset, dealloc from pg_stat_statements_info;
-- A high and rising dealloc means: entries were thrown away. The list is not complete.

with q as (
    select queryid, query, calls, total_exec_time, mean_exec_time, stddev_exec_time, max_exec_time,
           rows, shared_blks_hit, shared_blks_read, temp_blks_written, wal_bytes,
           sum(total_exec_time) over () as all_time
    from pg_stat_statements
    where dbid = (select oid from pg_database where datname = current_database())
)
select queryid,
       round((100 * total_exec_time / nullif(all_time, 0))::numeric, 1)      as percent_of_time,
       round((total_exec_time / 1000)::numeric, 0)                           as total_seconds,
       calls,
       round(mean_exec_time::numeric, 2)                                     as mean_ms,
       round(stddev_exec_time::numeric, 2)                                   as spread_ms,
       round(max_exec_time::numeric, 0)                                      as max_ms,
       round(rows::numeric / nullif(calls, 0), 1)                            as rows_per_call,
       round((shared_blks_hit + shared_blks_read)::numeric / nullif(calls, 0), 0) as blocks_per_call,
       round(temp_blks_written::numeric / nullif(calls, 0), 0)               as temp_blocks_per_call,
       left(regexp_replace(query, '\s+', ' ', 'g'), 120)                     as query
from q
order by total_exec_time desc
limit 25;
-- spread_ms larger than mean_ms: the same query is sometimes fast and sometimes slow.
-- Look for different values, waiting for locks, or a cold cache.
-- blocks_per_call large and rows_per_call small: it reads much to find little. An index may help.
