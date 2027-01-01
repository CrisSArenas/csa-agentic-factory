-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which tables exist, how are they kept, and which choices look strange?
-- Reads only. Needs: database role SNOWFLAKE.OBJECT_VIEWER. The view is up to 90 minutes late.
-- "bytes" is the current data only. Time Travel and fail-safe are not in it.
select
    table_catalog                                         as database_name,
    table_schema                                          as schema_name,
    table_name,
    case
        when is_dynamic = 'YES' then 'dynamic'
        when is_iceberg = 'YES' then 'iceberg'
        when is_hybrid = 'YES' then 'hybrid'
        when is_transient = 'YES' then 'transient'
        else 'permanent'
    end                                                   as kind,
    row_count,
    round(bytes / power(1024, 3), 1)                      as gb,
    retention_time                                        as retention_days,
    clustering_key,
    table_owner,
    array_to_string(array_construct_compact(
        iff(table_owner = 'ACCOUNTADMIN', 'owned by ACCOUNTADMIN', null),
        iff(clustering_key is not null and bytes < power(1024, 4), 'clustered below 1 TB', null),
        iff(created >= dateadd(day, -2, current_timestamp()) and row_count > 1000000,
            'new object with many rows: replaced in each run?', null)
    ), ', ')                                              as look_at
from snowflake.account_usage.tables
where deleted is null
  and table_type = 'BASE TABLE'
  and table_schema <> 'INFORMATION_SCHEMA'
order by bytes desc nulls last
limit 200;

-- Tables that were created again and again under the same name in the last 7 days.
-- Each time, history and change tracking start from zero.
select
    table_catalog as database_name,
    table_schema  as schema_name,
    table_name,
    count(*)      as times_created
from snowflake.account_usage.tables
where created >= dateadd(day, -7, current_timestamp())
  and table_type = 'BASE TABLE'
group by table_catalog, table_schema, table_name
having count(*) > 3
order by times_created desc
limit 100;
