-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which jobs failed, were skipped or became slower in the last 30 days?
-- Reads only. Needs: SELECT on system.lakeflow. Covers the workspaces of this cloud region.
-- Runs longer than one hour have several rows. Only the last one has a result, so runs are put together first.
with runs as (
    select
        workspace_id,
        job_id,
        run_id,
        min(period_start_time)                                                     as started,
        max(period_end_time)                                                       as ended,
        max(result_state)                                                          as result_state,
        max(termination_code)                                                      as termination_code
    from system.lakeflow.job_run_timeline
    where period_start_time >= current_date() - interval 30 days
      and run_type = 'JOB_RUN'
    group by workspace_id, job_id, run_id
),
names as (
    select workspace_id, job_id, name, run_as_user_name
    from system.lakeflow.jobs
    qualify row_number() over (partition by workspace_id, job_id order by change_time desc) = 1
)
select
    r.workspace_id,
    r.job_id,
    n.name,
    n.run_as_user_name,
    count(*)                                                                       as runs,
    count_if(r.result_state in ('FAILED', 'ERROR', 'TIMED_OUT'))                   as failed,
    count_if(r.result_state = 'SKIPPED')                                           as skipped,
    round(100 * count_if(r.result_state in ('FAILED', 'ERROR', 'TIMED_OUT')) / count(*), 1) as failed_percent,
    mode(case when r.result_state <> 'SUCCEEDED' then r.termination_code end)      as most_common_code,
    round(median(timestampdiff(second, r.started, r.ended)) / 60, 1)               as median_minutes,
    round(max(timestampdiff(second, r.started, r.ended)) / 60, 1)                  as longest_minutes
from runs r
left join names n on n.workspace_id = r.workspace_id and n.job_id = r.job_id
where r.result_state is not null
group by r.workspace_id, r.job_id, n.name, n.run_as_user_name
having failed + skipped > 0 or longest_minutes > 3 * median_minutes
order by failed desc, skipped desc
limit 100;
