-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: do the partitions have a healthy number and size?
-- Replace my_project.my_dataset. The view can read up to 1,000 tables, so add a filter on table_name for larger datasets.
-- Reads only. Needs: bigquery.tables.get and bigquery.tables.list, for example the role BigQuery Data Viewer.
-- The size of 10 GiB is the guide value of the official docs for the average partition, not a hard limit.
with partitions as (
  select
    table_name,
    partition_id,
    total_rows,
    total_logical_bytes / pow(1024, 3) as gib
  from `my_project.my_dataset.INFORMATION_SCHEMA.PARTITIONS`
  where partition_id is not null
)
select
  table_name,
  countif(partition_id not in ('__NULL__', '__UNPARTITIONED__'))                    as partition_count,
  round(sum(gib), 1)                                                                as total_gib,
  round(avg(if(partition_id not in ('__NULL__', '__UNPARTITIONED__'), gib, null)), 2) as average_gib,
  round(max(gib), 1)                                                                as largest_gib,
  sum(if(partition_id = '__NULL__', total_rows, 0))                                 as rows_without_date,
  sum(if(partition_id = '__UNPARTITIONED__', total_rows, 0))                        as rows_waiting,
  case
    when countif(partition_id not in ('__NULL__', '__UNPARTITIONED__')) > 8000 then 'close to the limit of 10,000'
    when avg(if(partition_id not in ('__NULL__', '__UNPARTITIONED__'), gib, null)) < 1 then 'very small: use month or year, or only clusters'
    when avg(if(partition_id not in ('__NULL__', '__UNPARTITIONED__'), gib, null)) < 10 then 'small: compare with larger partitions'
    when max(gib) > 10 * avg(if(partition_id not in ('__NULL__', '__UNPARTITIONED__'), gib, null)) then 'uneven: look at the largest one'
    else 'fine'
  end                                                                               as advice
from partitions
group by table_name
order by partition_count desc;
