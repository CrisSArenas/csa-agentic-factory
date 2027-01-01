-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which tasks fail, are skipped, wait, or became slower?
-- Reads only. Needs: database role SNOWFLAKE.USAGE_VIEWER. The view is up to 45 minutes late.
-- Many skipped runs: the work takes longer than the schedule allows, or the WHEN condition was false.
select
    database_name || '.' || schema_name || '.' || name                          as task_name,
    count_if(state = 'SUCCEEDED')                                               as succeeded,
    count_if(state = 'FAILED')                                                  as failed,
    count_if(state = 'SKIPPED')                                                 as skipped,
    round(median(datediff(second, scheduled_time, query_start_time)), 0)        as median_wait_seconds,
    round(median(iff(scheduled_time >= dateadd(day, -7, current_timestamp()),
        datediff(second, query_start_time, completed_time), null)), 0)          as median_run_last_7_days,
    round(median(iff(scheduled_time < dateadd(day, -7, current_timestamp()),
        datediff(second, query_start_time, completed_time), null)), 0)          as median_run_before,
    max(iff(state = 'SUCCEEDED', completed_time, null))                         as last_success,
    max_by(error_message, iff(state = 'FAILED', completed_time, null))          as last_error
from snowflake.account_usage.task_history
where scheduled_time >= dateadd(day, -28, current_timestamp())
group by 1
order by failed desc, skipped desc
limit 200;
