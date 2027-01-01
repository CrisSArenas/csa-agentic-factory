-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which active jobs run as a person, or have no timeout and no health rule?
-- Reads only. Needs: SELECT on system.lakeflow. Covers the workspaces of this cloud region.
-- The columns for identity, timeout and pause are empty for jobs that nobody changed since early December 2025.
-- Such jobs, and values that were never set, are shown as "not known". Look at them in the workspace.
with latest as (
    select *
    from system.lakeflow.jobs
    qualify row_number() over (partition by workspace_id, job_id order by change_time desc) = 1
),
active as (
    select workspace_id, job_id, count(distinct run_id) as runs_30_days
    from system.lakeflow.job_run_timeline
    where period_start_time >= current_date() - interval 30 days
    group by workspace_id, job_id
)
select
    j.workspace_id,
    j.job_id,
    j.name,
    a.runs_30_days,
    j.run_as_user_name,
    case when j.run_as_user_name is null then 'not known'
         when j.run_as_user_name like '%@%' then 'PERSON'
         else 'service principal or group' end                       as runs_as,
    case when j.timeout_seconds > 0 then concat(round(j.timeout_seconds / 60), ' min')
         when j.timeout_seconds = 0 then 'NONE'
         else 'not known' end                                         as timeout,
    coalesce(size(j.health_rules), 0) > 0                             as has_health_rule,
    j.paused
from latest j
join active a on a.workspace_id = j.workspace_id and a.job_id = j.job_id
where j.delete_time is null
  and (   j.run_as_user_name is null
       or j.run_as_user_name like '%@%'
       or coalesce(j.timeout_seconds, 0) = 0)
order by a.runs_30_days desc
limit 200;
