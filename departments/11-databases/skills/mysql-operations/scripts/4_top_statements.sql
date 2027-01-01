-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which statements use the most time, and which read much to return little?
-- Reads only. MySQL 8.4 and 9.7. Numbers count since the start or the last reset of the table.
-- Timer values are in picoseconds: divide by 1e12 for seconds.
select schema_name,
       count_star                                                       as calls,
       round(sum_timer_wait / 1e12, 0)                                  as total_seconds,
       round(avg_timer_wait / 1e9, 2)                                   as avg_ms,
       round(max_timer_wait / 1e9, 0)                                   as max_ms,
       round(sum_lock_time / 1e12, 0)                                   as lock_seconds,
       round(sum_rows_examined / nullif(count_star, 0), 0)              as examined_per_call,
       round(sum_rows_sent / nullif(count_star, 0), 1)                  as sent_per_call,
       sum_created_tmp_disk_tables                                      as disk_temp_tables,
       sum_no_index_used                                                as without_index,
       first_seen, last_seen,
       left(digest_text, 120)                                           as statement_text
from performance_schema.events_statements_summary_by_digest
where schema_name is not null
order by sum_timer_wait desc
limit 25;
-- A row with an empty digest collects everything that did not fit into the table. If it is large, the list is not complete.
