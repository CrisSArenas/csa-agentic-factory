-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: how much of the slots we pay for is really used?
-- Run it in the administration project of the reservations. The jobs run in other projects, so the jobs view is the one for the organization.
-- Baseline slots are counted in full. A commitment has its own price, so use the contract for money.
-- Reads only. Needs: bigquery.reservations.list on the project, and bigquery.jobs.listAll on the organization.
with paid as (
  select
    date(period_start)                                      as day,
    reservation_id,
    sum(slots_assigned * 60) / 3600                         as baseline_slot_hours,
    sum(coalesce(period_autoscale_slot_seconds, 0)) / 3600  as autoscale_slot_hours
  from `region-eu`.INFORMATION_SCHEMA.RESERVATIONS_TIMELINE
  where period_start >= timestamp_sub(timestamp_trunc(current_timestamp(), day), interval 14 day)
    and period_start < timestamp_trunc(current_timestamp(), day)
  group by day, reservation_id
),
used as (
  select
    date(period_start)                as day,
    reservation_id,
    sum(period_slot_ms) / 3600000     as used_slot_hours
  from `region-eu`.INFORMATION_SCHEMA.JOBS_TIMELINE_BY_ORGANIZATION
  where job_creation_time >= timestamp_sub(timestamp_trunc(current_timestamp(), day), interval 15 day)
    and period_start >= timestamp_sub(timestamp_trunc(current_timestamp(), day), interval 14 day)
    and period_start < timestamp_trunc(current_timestamp(), day)
    and (statement_type is null or statement_type != 'SCRIPT')
  group by day, reservation_id
)
select
  paid.day,
  paid.reservation_id,
  round(paid.baseline_slot_hours, 1)   as baseline_slot_hours,
  round(paid.autoscale_slot_hours, 1)  as autoscale_slot_hours,
  round(used.used_slot_hours, 1)       as used_slot_hours,
  round(100 * safe_divide(used.used_slot_hours, paid.baseline_slot_hours + paid.autoscale_slot_hours)) as percent_used
from paid
left join used
  on used.day = paid.day
 and used.reservation_id = paid.reservation_id
order by paid.day desc, autoscale_slot_hours desc;
