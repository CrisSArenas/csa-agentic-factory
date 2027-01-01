-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which kinds of queries use the most time? Queries that differ only in their values count as one.
-- Reads only. Provisioned and Serverless. Needs: superuser, or the role sys:monitor.
-- The text can contain personal data. Do not paste it into tickets without a look.
select
    generic_query_hash,
    min(query_type)                                             as query_type,
    count(*)                                                    as runs,
    round(sum(execution_time) / 60000000.0, 1)                  as total_minutes,
    round(avg(execution_time) / 1000000.0, 1)                   as average_seconds,
    round(max(execution_time) / 1000000.0, 1)                   as longest_seconds,
    round(avg(queue_time) / 1000000.0, 1)                       as average_queue_seconds,
    sum(case when status = 'failed' then 1 else 0 end)          as failed,
    count(distinct user_id)                                     as users,
    max(query_id)                                               as example_query_id,
    min(left(query_text, 150))                                  as example_text
from sys_query_history
where start_time >= dateadd(day, -7, getdate())
  and execution_time > 0
  and not coalesce(result_cache_hit, false)
group by generic_query_hash
order by total_minutes desc
limit 30;
