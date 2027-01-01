-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which tables use storage for old versions, and not for data?
-- Reads only. Needs: USAGE_VIEWER. Hybrid tables are not in this view.
select
    table_catalog || '.' || table_schema || '.' || table_name                as table_name_full,
    is_transient,
    deleted                                                                  as is_dropped,
    round(active_bytes / power(1024, 3), 1)                                  as active_gb,
    round(time_travel_bytes / power(1024, 3), 1)                             as time_travel_gb,
    round(failsafe_bytes / power(1024, 3), 1)                                as failsafe_gb,
    round(retained_for_clone_bytes / power(1024, 3), 1)                      as kept_for_clones_gb,
    time_travel_gb + failsafe_gb + kept_for_clones_gb                        as extra_gb
from snowflake.account_usage.table_storage_metrics
where time_travel_bytes + failsafe_bytes + retained_for_clone_bytes > 0
order by extra_gb desc
limit 50;
