-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which warehouses are paid for while nothing runs?
-- Idle = compute credits minus credits used by queries.
-- Adaptive warehouses have no value here (null), so they are left out.
-- Reads only. Needs: database role SNOWFLAKE.USAGE_VIEWER.
select
    warehouse_name,
    round(sum(credits_used_compute), 1)                                            as credits_paid,
    round(sum(credits_used_compute) - sum(credits_attributed_compute_queries), 1)  as credits_idle,
    round(100 * credits_idle / nullif(credits_paid, 0), 0)                         as idle_percent
from snowflake.account_usage.warehouse_metering_history
where start_time >= dateadd(day, -30, current_date)
  and start_time <  current_date
  and warehouse_id > 0
group by warehouse_name
having count(credits_attributed_compute_queries) > 0
order by credits_idle desc;

-- The settings behind it. Empty or 0 in auto_suspend means: it never stops.
show warehouses;
select "name", "size", "auto_suspend", "auto_resume", "min_cluster_count", "max_cluster_count", "resource_monitor"
from table(result_scan(last_query_id()))
order by "auto_suspend" desc nulls first;
