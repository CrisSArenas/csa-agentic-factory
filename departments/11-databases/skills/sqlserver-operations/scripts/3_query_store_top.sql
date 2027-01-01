-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which queries cost the most in the last 24 hours, and did their plan change?
-- Reads only. Run it inside the database. Needs: Query Store on, and VIEW DATABASE PERFORMANCE STATE
-- (2022 and later) or VIEW DATABASE STATE (older).

-- First: does Query Store really record? READ_ONLY means it stopped, often because it is full.
select desired_state_desc, actual_state_desc, readonly_reason, current_storage_size_mb, max_storage_size_mb,
       query_capture_mode_desc, stale_query_threshold_days
from sys.database_query_store_options;

-- Durations are stored in microseconds.
with r as (
    select p.query_id, p.plan_id, p.is_forced_plan, p.force_failure_count,
           sum(s.count_executions)                                as runs,
           sum(s.avg_duration * s.count_executions) / 1000.0      as duration_ms,
           sum(s.avg_cpu_time * s.count_executions) / 1000.0      as cpu_ms,
           sum(s.avg_logical_io_reads * s.count_executions)       as reads,
           max(s.max_duration) / 1000.0                           as max_ms
    from sys.query_store_runtime_stats as s
    join sys.query_store_runtime_stats_interval as i on i.runtime_stats_interval_id = s.runtime_stats_interval_id
    join sys.query_store_plan as p on p.plan_id = s.plan_id
    where i.start_time >= dateadd(hour, -24, sysdatetimeoffset())
    group by p.query_id, p.plan_id, p.is_forced_plan, p.force_failure_count
)
select top (25)
       r.query_id,
       count(*)                                                                  as plans_used,
       sum(r.runs)                                                               as runs,
       cast(sum(r.cpu_ms) / 1000 as decimal(18, 1))                              as cpu_seconds,
       cast(sum(r.duration_ms) / nullif(sum(r.runs), 0) as decimal(18, 1))       as avg_ms,
       cast(min(r.duration_ms / nullif(r.runs, 0)) as decimal(18, 1))            as best_plan_avg_ms,
       cast(max(r.duration_ms / nullif(r.runs, 0)) as decimal(18, 1))            as worst_plan_avg_ms,
       cast(max(r.max_ms) as decimal(18, 0))                                     as slowest_ms,
       cast(sum(r.reads) / nullif(sum(r.runs), 0) as decimal(18, 0))             as reads_per_run,
       max(cast(r.is_forced_plan as int))                                        as has_forced_plan,
       sum(r.force_failure_count)                                                as force_failures,
       object_name(max(q.object_id))                                             as procedure_name,
       left(max(t.query_sql_text), 200)                                          as query_text
from r
join sys.query_store_query as q on q.query_id = r.query_id
join sys.query_store_query_text as t on t.query_text_id = q.query_text_id
group by r.query_id
order by sum(r.cpu_ms) desc;
-- plans_used above 1 and a large gap between best and worst: read "parameter sensitivity" in references/failures.md.
-- A best plan that only served small customers proves nothing. Compare the same values.
