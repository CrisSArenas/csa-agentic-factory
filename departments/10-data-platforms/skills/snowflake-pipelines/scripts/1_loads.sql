-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which files failed, came in only in part, or were loaded more than once?
-- Reads only. Needs: database role SNOWFLAKE.USAGE_VIEWER.
-- The view is usually up to 2 hours late, and up to 2 days for tables with very few loads.

-- 1. Files with errors in the last 7 days, newest first.
select
    table_catalog_name || '.' || table_schema_name || '.' || table_name  as target_table,
    coalesce(pipe_name, 'COPY INTO')                                     as loaded_by,
    status,
    file_name,
    row_parsed,
    row_count                                                            as rows_loaded,
    error_count,
    first_error_column_name,
    first_error_message,
    last_load_time
from snowflake.account_usage.copy_history
where last_load_time >= dateadd(day, -7, current_timestamp())
  and lower(status) in ('load failed', 'partially loaded')
order by last_load_time desc
limit 500;

-- 2. The same file loaded more than once into the same table in the last 30 days.
-- Two lines can be right: for example, the table was emptied on purpose in between.
select
    table_catalog_name || '.' || table_schema_name || '.' || table_name  as target_table,
    stage_location,
    file_name,
    count(*)                                                             as loads,
    sum(row_count)                                                       as rows_loaded,
    listagg(distinct coalesce(pipe_name, 'COPY INTO'), ', ')             as loaded_by,
    min(last_load_time)                                                  as first_load,
    max(last_load_time)                                                  as last_load
from snowflake.account_usage.copy_history
where last_load_time >= dateadd(day, -30, current_timestamp())
  and lower(status) in ('loaded', 'partially loaded')
group by 1, 2, 3
having count(*) > 1
order by last_load desc
limit 500;
