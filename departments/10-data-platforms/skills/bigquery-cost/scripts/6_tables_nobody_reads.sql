-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which large tables did no query of this project read in the last 90 days?
-- A table in this list is a question for its owner, not a table to delete. Other projects, exports and the Storage Read API are not visible here.
-- With rights on the organization, use JOBS_BY_ORGANIZATION instead of JOBS.
-- Reads only. Needs: BigQuery Resource Viewer and BigQuery Metadata Viewer.
with read_tables as (
  select distinct
    source.project_id,
    source.dataset_id,
    source.table_id
  from `region-eu`.INFORMATION_SCHEMA.JOBS as jobs
  cross join unnest(jobs.referenced_tables) as source
  where jobs.creation_time >= timestamp_sub(current_timestamp(), interval 90 day)
    and jobs.job_type = 'QUERY'
)
select
  storage.table_schema                                        as dataset,
  storage.table_name,
  round(storage.total_logical_bytes / pow(1024, 3), 1)        as logical_gib,
  date(storage.creation_time)                                 as created_on,
  date(storage.storage_last_modified_time)                    as last_written_on
from `region-eu`.INFORMATION_SCHEMA.TABLE_STORAGE as storage
left join read_tables
  on read_tables.project_id = storage.project_id
 and read_tables.dataset_id = storage.table_schema
 and read_tables.table_id = storage.table_name
where read_tables.table_id is null
  and not storage.deleted
  and storage.table_type = 'BASE TABLE'
order by logical_gib desc
limit 50;
