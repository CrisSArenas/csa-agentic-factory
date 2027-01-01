-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which kinds of query cost the most in total?
-- Groups queries that differ only in their values. Without idle time and without queries below about 100 ms.
-- Reads only. Needs: USAGE_VIEWER or GOVERNANCE_VIEWER.
with cost as (
    select
        query_parameterized_hash,
        count(*)                                                                as runs,
        count(distinct user_name)                                               as users,
        sum(credits_attributed_compute + coalesce(credits_used_query_acceleration, 0)) as credits,
        max_by(query_id, start_time)                                            as latest_query_id,
        listagg(distinct warehouse_name, ', ')                                  as warehouses
    from snowflake.account_usage.query_attribution_history
    where start_time >= dateadd(day, -30, current_date)
      and start_time <  current_date
    group by query_parameterized_hash
)
select
    round(cost.credits, 2)               as credits,
    cost.runs,
    round(cost.credits / cost.runs, 5)   as credits_per_run,
    cost.users,
    cost.warehouses,
    history.query_tag,
    history.user_name                    as latest_user,
    left(history.query_text, 200)        as example,
    cost.latest_query_id
from cost
left join snowflake.account_usage.query_history as history
  on history.query_id = cost.latest_query_id
 and history.start_time >= dateadd(day, -31, current_date)
order by cost.credits desc
limit 25;
