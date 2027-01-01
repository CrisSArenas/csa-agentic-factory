-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which managed tables have many small files, no automatic care, or a person as owner?
-- Reads only. Needs: SELECT on system.storage.table_metrics_history (ask an account admin).
-- It covers managed tables, materialized views and streaming tables of this region. No external tables.
-- Small tables are left out, because their layout does not matter.
with latest as (
    select *
    from system.storage.table_metrics_history
    where snapshot_date >= current_date() - interval 7 days
    qualify row_number() over (partition by metastore_id, table_id order by snapshot_date desc) = 1
)
select
    concat_ws('.', catalog_name, schema_name, table_name)                  as table_full_name,
    table_type,
    round(active_bytes / pow(1024, 3), 1)                                  as size_gb,
    active_files,
    round(active_bytes / nullif(active_files, 0) / pow(1024, 2), 1)        as mb_per_file,
    predictive_optimization_enabled,
    table_owner,
    concat_ws('; ',
        case when active_bytes / nullif(active_files, 0) < 16 * pow(1024, 2)
             then 'many small files: look for partitions or very frequent writes' end,
        case when predictive_optimization_enabled = false
             then 'no automatic care: who runs OPTIMIZE and VACUUM?' end,
        case when table_owner like '%@%'
             then 'a person is the owner: move it to a group' end)         as look_at
from latest
where table_dropped_time is null
  and active_bytes > 10 * pow(1024, 3)
order by active_files desc
limit 100;
