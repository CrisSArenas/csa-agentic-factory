-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which queries on files in S3 read too much?
-- Reads only. Provisioned and Serverless. Needs: superuser, or the role sys:monitor.
-- All partitions read: the filter is not on the partition column. Small files: many files, few MB each.
-- On clusters that use Redshift Spectrum (RA3), the scanned data is billed.
select
    query_id,
    trim(table_name)                                            as table_name,
    trim(file_format)                                           as file_format,
    sum(total_partitions)                                       as partitions,
    sum(qualified_partitions)                                   as partitions_read,
    sum(scanned_files)                                          as files,
    round(sum(returned_bytes) / 1024.0 / 1024 / 1024, 2)        as gb_scanned,
    round(sum(returned_bytes) / 1024.0 / 1024 / nullif(sum(scanned_files), 0), 1) as mb_per_file,
    max(trim(warning_message))                                  as warning
from sys_external_query_detail
where start_time >= dateadd(day, -7, getdate())
  and trim(source_type) = 'S3'
group by 1, 2, 3
order by gb_scanned desc
limit 50;
