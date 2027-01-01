-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: do queries wait, or do they work? By hour, for the last 7 days.
-- Reads only. Provisioned and Serverless. On Serverless, this query itself is billed.
-- Needs: superuser, or the role sys:monitor. Otherwise you see only your own queries.
-- All times in the view are in microseconds. Here they are minutes, added up over all queries.
select
    date_trunc('hour', start_time)                              as hour,
    count(*)                                                    as queries,
    sum(case when result_cache_hit then 1 else 0 end)           as from_cache,
    round(sum(queue_time)     / 60000000.0, 1)                  as queue_minutes,
    round(sum(lock_wait_time) / 60000000.0, 1)                  as lock_minutes,
    round(sum(planning_time)  / 60000000.0, 1)                  as planning_minutes,
    round(sum(compile_time)   / 60000000.0, 1)                  as compile_minutes,
    round(sum(execution_time) / 60000000.0, 1)                  as execution_minutes,
    round(100.0 * sum(queue_time) / nullif(sum(elapsed_time), 0), 0) as queue_percent,
    round(max(elapsed_time) / 60000000.0, 1)                    as longest_query_minutes
from sys_query_history
where start_time >= dateadd(day, -7, getdate())
  and query_type in ('SELECT', 'INSERT', 'UPDATE', 'DELETE', 'COPY', 'UNLOAD', 'CTAS')
group by 1
order by 1;
