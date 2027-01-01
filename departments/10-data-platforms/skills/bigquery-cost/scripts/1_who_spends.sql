-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which users and programs cause the query cost, and what grew?
-- Replace region-eu. Run it in each project and region, or use JOBS_BY_ORGANIZATION.
-- Reads only. Needs: BigQuery Resource Viewer. Ends with yesterday (UTC). The bill uses Pacific time, so days differ a little.
with jobs as (
  select
    user_email,
    if(reservation_id is null, 'on-demand', reservation_id)                        as paid_by,
    creation_time >= timestamp_sub(timestamp_trunc(current_timestamp(), day), interval 30 day) as is_recent,
    total_bytes_billed / pow(1024, 4)                                              as tib,
    total_slot_ms / 3600000                                                        as slot_hours,
    total_bytes_billed is null and error_result is null and not coalesce(cache_hit, false) as is_hidden
  from `region-eu`.INFORMATION_SCHEMA.JOBS
  where creation_time >= timestamp_sub(timestamp_trunc(current_timestamp(), day), interval 60 day)
    and creation_time < timestamp_trunc(current_timestamp(), day)
    and job_type = 'QUERY'
    and (statement_type is null or statement_type != 'SCRIPT')
)
select
  paid_by,
  user_email,
  countif(is_recent)                                  as queries_last_30_days,
  round(sum(if(is_recent, tib, 0)), 2)                as tib_last_30_days,
  round(sum(if(is_recent, 0, tib)), 2)                as tib_days_31_to_60,
  round(sum(if(is_recent, slot_hours, 0)), 1)         as slot_hours_last_30_days,
  round(sum(if(is_recent, 0, slot_hours)), 1)         as slot_hours_days_31_to_60,
  countif(is_hidden)                                  as queries_with_hidden_bytes
from jobs
group by paid_by, user_email
order by tib_last_30_days desc, slot_hours_last_30_days desc
limit 50;
