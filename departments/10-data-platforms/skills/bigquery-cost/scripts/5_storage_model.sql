-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: is logical or physical storage billing cheaper for each dataset?
-- Time travel and fail-safe cost money only in the physical model. They are part of this calculation.
-- Replace the four prices with those of YOUR region. These are list prices for us-central1, read on 2026-12-31, for each GiB and month.
-- Reads only. Needs: BigQuery Metadata Viewer.
with prices as (
  select 0.023 as active_logical, 0.016 as long_logical, 0.040 as active_physical, 0.020 as long_physical
),
sizes as (
  select
    table_schema                                                                     as dataset,
    sum(if(deleted, 0, active_logical_bytes)) / pow(1024, 3)                         as active_logical_gib,
    sum(if(deleted, 0, long_term_logical_bytes)) / pow(1024, 3)                      as long_logical_gib,
    sum(active_physical_bytes + fail_safe_physical_bytes) / pow(1024, 3)             as active_physical_gib,
    sum(long_term_physical_bytes) / pow(1024, 3)                                     as long_physical_gib,
    sum(time_travel_physical_bytes + fail_safe_physical_bytes) / pow(1024, 3)        as old_versions_gib
  from `region-eu`.INFORMATION_SCHEMA.TABLE_STORAGE
  where table_type = 'BASE TABLE'
  group by dataset
)
select
  dataset,
  round(active_logical_gib + long_logical_gib)                                       as logical_gib,
  round(active_physical_gib + long_physical_gib)                                     as physical_gib,
  round(old_versions_gib)                                                            as old_versions_gib,
  round(active_logical_gib * active_logical + long_logical_gib * long_logical, 2)    as usd_logical,
  round(active_physical_gib * active_physical + long_physical_gib * long_physical, 2) as usd_physical,
  round(active_logical_gib * active_logical + long_logical_gib * long_logical
      - active_physical_gib * active_physical - long_physical_gib * long_physical, 2) as usd_saved_with_physical
from sizes
cross join prices
order by abs(usd_saved_with_physical) desc;
