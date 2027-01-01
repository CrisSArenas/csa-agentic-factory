-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: is each warehouse too small, too large, or short of clusters?
-- remote spilling -> too small for the work. waiting -> more clusters. neither -> try one size smaller.
-- Reads only. Needs: GOVERNANCE_VIEWER.
select
    warehouse_name,
    warehouse_size,
    count(*)                                                                    as queries,
    round(median(execution_time) / 1000, 1)                                     as median_seconds,
    round(approx_percentile(execution_time, 0.95) / 1000, 1)                    as slow_5_percent_seconds,
    round(100 * avg(iff(queued_overload_time > 1000, 1, 0)), 1)                 as percent_waiting,
    round(100 * avg(iff(bytes_spilled_to_remote_storage > 0, 1, 0)), 2)         as percent_remote_spill,
    round(sum(bytes_spilled_to_remote_storage) / power(1024, 3), 1)             as remote_spill_gb,
    case
        when percent_remote_spill >= 1 then 'too small, or the query is too large'
        when percent_waiting >= 5      then 'needs more clusters or its own warehouse'
        when slow_5_percent_seconds < 10 then 'try one size smaller'
        else 'no clear sign'
    end                                                                         as first_idea
from snowflake.account_usage.query_history
where start_time >= dateadd(day, -14, current_date)
  and start_time <  current_date
  and warehouse_size is not null
  and execution_status = 'SUCCESS'
group by warehouse_name, warehouse_size
having count(*) >= 50
order by queries desc;
