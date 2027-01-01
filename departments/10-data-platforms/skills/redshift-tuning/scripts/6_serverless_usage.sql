-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: when does Serverless use capacity, and is somebody really working then?
-- Reads only. Serverless only. Needs: superuser, or the role sys:monitor. The view keeps 7 days.
-- Multiply RPU hours by the price of your region to get money. Storage is billed separately.
-- Hours with cost and almost no queries: look for health checks of a connection pool, or an open transaction.
with usage_by_hour as (
    select
        date_trunc('hour', start_time)                          as hour,
        sum(charged_seconds) / 3600.0                           as rpu_hours,
        max(compute_capacity)                                   as highest_rpu,
        sum(charged_extra_compute_for_automatic_optimization_seconds) / 3600.0 as automation_rpu_hours
    from sys_serverless_usage
    group by 1
),
queries_by_hour as (
    select
        date_trunc('hour', start_time)                          as hour,
        count(*)                                                as queries,
        sum(case when execution_time < 100000 then 1 else 0 end) as tiny_queries
    from sys_query_history
    where start_time >= dateadd(day, -7, getdate())
    group by 1
)
select
    u.hour,
    round(u.rpu_hours, 2)                                       as rpu_hours,
    round(u.highest_rpu, 0)                                     as highest_rpu,
    round(u.automation_rpu_hours, 2)                            as automation_rpu_hours,
    coalesce(q.queries, 0)                                      as queries,
    coalesce(q.tiny_queries, 0)                                 as tiny_queries
from usage_by_hour u
left join queries_by_hour q on q.hour = u.hour
order by u.hour;
