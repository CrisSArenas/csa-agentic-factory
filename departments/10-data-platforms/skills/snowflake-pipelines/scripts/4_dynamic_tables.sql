-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which dynamic tables fail, are late, or are rebuilt completely?
-- Reads only. Needs: database role SNOWFLAKE.USAGE_VIEWER. The view is up to 3 hours late.
-- upstream_failed: this table is healthy. Look for the failing one above it.
-- full or reinitialized often: see "Dynamic tables" in the failures page of the skill snowflake-design.
select
    database_name || '.' || schema_name || '.' || name                       as dynamic_table,
    max(target_lag_sec)                                                      as target_lag_seconds,
    count_if(state = 'FAILED')                                               as failed,
    count_if(state = 'UPSTREAM_FAILED')                                      as upstream_failed,
    count_if(state = 'SUCCEEDED' and refresh_end_time > completion_target)   as finished_late,
    count_if(refresh_action = 'NO_DATA')                                     as nothing_new,
    count_if(refresh_action = 'INCREMENTAL')                                 as in_parts,
    count_if(refresh_action = 'FULL')                                        as full_refresh,
    count_if(refresh_action = 'REINITIALIZE')                                as reinitialized,
    max_by(reinit_reason, iff(refresh_action = 'REINITIALIZE', refresh_start_time, null)) as last_reinit_reason,
    max(iff(state = 'SUCCEEDED', data_timestamp, null))                      as data_is_from,
    max_by(state_message, iff(state = 'FAILED', refresh_start_time, null))   as last_error
from snowflake.account_usage.dynamic_table_refresh_history
where refresh_start_time >= dateadd(day, -7, current_timestamp())
group by 1
order by failed desc, reinitialized desc, full_refresh desc
limit 200;
