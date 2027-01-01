-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: could every database be restored, and why does a log file not shrink or reuse its space?
-- Reads only. Not for Azure SQL Database, which makes its own backups.
-- Needs: read access to msdb, and VIEW SERVER STATE or its newer parts.
-- This shows that backups were WRITTEN. Only a restore shows that they work.
select d.name, d.state_desc, d.recovery_model_desc, d.compatibility_level, d.page_verify_option_desc,
       d.is_read_committed_snapshot_on as rcsi, d.is_query_store_on as query_store, d.log_reuse_wait_desc,
       b.last_full, b.last_diff, b.last_log,
       case when b.last_full is null then 'NO FULL BACKUP KNOWN HERE'
            when d.recovery_model_desc <> 'SIMPLE' and b.last_log is null then 'NO LOG BACKUP: the log grows, and no point in time'
            when d.recovery_model_desc <> 'SIMPLE' and b.last_log < dateadd(hour, -2, getdate()) then 'log backup is older than 2 hours'
            else '' end as look_at
from sys.databases as d
outer apply (
    select max(case when s.type = 'D' and s.is_copy_only = 0 then s.backup_finish_date end) as last_full,
           max(case when s.type = 'I' then s.backup_finish_date end)                        as last_diff,
           max(case when s.type = 'L' then s.backup_finish_date end)                        as last_log
    from msdb.dbo.backupset as s
    where s.database_name = d.name
) as b
where d.name <> 'tempdb'
order by d.name;
-- In an availability group, backups may be made on another replica. Ask there too.

-- Size and use of each log. Needs SQL Server 2016 SP2 or later. Many thousands of small VLFs make recovery slow.
select d.name, cast(l.total_log_size_mb as decimal(18, 0)) as log_mb, cast(l.active_log_size_mb as decimal(18, 0)) as active_mb,
       l.total_vlf_count as vlfs, l.log_truncation_holdup_reason, l.log_since_last_log_backup_mb
from sys.databases as d
cross apply sys.dm_db_log_stats(d.database_id) as l
order by l.total_log_size_mb desc;
