-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which indexes are never read, and which ones did the optimizer wish for?
-- Reads only. Run it inside the database. Both views start empty after each restart.
select sqlserver_start_time as counting_since, datediff(day, sqlserver_start_time, sysdatetime()) as days
from sys.dm_os_sys_info;

-- A. Written, but not read. Check readable secondaries too: each server counts for itself.
select top (30)
       object_schema_name(i.object_id) + '.' + object_name(i.object_id) as table_name, i.name as index_name,
       coalesce(u.user_seeks + u.user_scans + u.user_lookups, 0) as reads, coalesce(u.user_updates, 0) as writes,
       z.size_mb
from sys.indexes as i
left join sys.dm_db_index_usage_stats as u
       on u.object_id = i.object_id and u.index_id = i.index_id and u.database_id = db_id()
cross apply (select sum(a.used_page_count) * 8 / 1024 as size_mb from sys.dm_db_partition_stats as a
             where a.object_id = i.object_id and a.index_id = i.index_id) as z
where objectproperty(i.object_id, 'IsUserTable') = 1
  and i.index_id > 1 and i.is_primary_key = 0 and i.is_unique = 0 and i.is_disabled = 0
  and coalesce(u.user_seeks + u.user_scans + u.user_lookups, 0) = 0
order by z.size_mb desc;

-- B. Wishes of the optimizer. Raw material, not a to-do list: the column order is not given,
-- and several rows often ask for nearly the same index.
select top (30)
       d.statement as table_name, d.equality_columns, d.inequality_columns, d.included_columns,
       s.user_seeks + s.user_scans as times_wanted, cast(s.avg_user_impact as decimal(5, 1)) as guessed_percent_better,
       cast(s.avg_total_user_cost * s.avg_user_impact * (s.user_seeks + s.user_scans) / 100 as decimal(18, 0)) as weight
from sys.dm_db_missing_index_details as d
join sys.dm_db_missing_index_groups as g on g.index_handle = d.index_handle
join sys.dm_db_missing_index_group_stats as s on s.group_handle = g.index_group_handle
where d.database_id = db_id()
order by weight desc;
