-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: what would the on-demand queries of this project cost with slots?
-- This is an estimate. It assumes that the autoscaler holds the highest second of each minute, in steps of 50, up to your maximum.
-- Replace the three values in settings with the prices of YOUR region and contract. These are list prices for us-central1, read on 2026-12-31.
-- Reads only. Needs: bigquery.jobs.listAll on the project.
with settings as (
  select 6.25 as usd_per_tib, 0.06 as usd_per_slot_hour, 400 as max_slots
),
seconds as (
  select
    period_start,
    sum(period_slot_ms) / 1000 as slots
  from `region-eu`.INFORMATION_SCHEMA.JOBS_TIMELINE
  where job_creation_time >= timestamp_sub(timestamp_trunc(current_timestamp(), day), interval 30 day)
    and job_creation_time < timestamp_trunc(current_timestamp(), day)
    and job_type = 'QUERY'
    and reservation_id is null
    and (statement_type is null or statement_type != 'SCRIPT')
  group by period_start
),
minutes as (
  select
    timestamp_trunc(period_start, minute) as minute_start,
    max(slots)                            as highest_slots,
    sum(slots)                            as used_slot_seconds
  from seconds
  group by minute_start
),
with_slots as (
  select
    sum(used_slot_seconds) / 3600 as used_slot_hours,
    sum(greatest(used_slot_seconds, 60 * least(max_slots, 50 * ceil(highest_slots / 50)))) / 3600 as estimated_slot_hours,
    countif(highest_slots > max_slots) as minutes_above_maximum
  from minutes
  cross join settings
),
on_demand as (
  select sum(total_bytes_billed) / pow(1024, 4) as tib
  from `region-eu`.INFORMATION_SCHEMA.JOBS
  where creation_time >= timestamp_sub(timestamp_trunc(current_timestamp(), day), interval 30 day)
    and creation_time < timestamp_trunc(current_timestamp(), day)
    and job_type = 'QUERY'
    and reservation_id is null
    and (statement_type is null or statement_type != 'SCRIPT')
)
select
  round(on_demand.tib, 1)                                              as tib,
  round(with_slots.used_slot_hours)                                    as used_slot_hours,
  round(with_slots.estimated_slot_hours)                               as estimated_slot_hours,
  round(safe_divide(with_slots.estimated_slot_hours, on_demand.tib))   as slot_hours_for_each_tib,
  round(settings.usd_per_tib / settings.usd_per_slot_hour)             as break_even_slot_hours_for_each_tib,
  round(on_demand.tib * settings.usd_per_tib)                          as usd_on_demand,
  round(with_slots.estimated_slot_hours * settings.usd_per_slot_hour)  as usd_with_slots,
  with_slots.minutes_above_maximum
from on_demand
cross join with_slots
cross join settings;
