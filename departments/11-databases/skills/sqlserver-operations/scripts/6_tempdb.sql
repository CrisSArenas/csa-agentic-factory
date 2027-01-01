-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: who fills tempdb?
-- Reads only. Needs: VIEW SERVER PERFORMANCE STATE (2022 and later) or VIEW SERVER STATE (older).
select sum(user_object_reserved_page_count) * 8 / 1024      as temp_tables_mb,
       sum(internal_object_reserved_page_count) * 8 / 1024  as sorts_and_hashes_mb,
       sum(version_store_reserved_page_count) * 8 / 1024    as row_versions_mb,
       sum(unallocated_extent_page_count) * 8 / 1024        as free_mb
from tempdb.sys.dm_db_file_space_usage;
-- row_versions_mb large: one old transaction holds the version store. See the last query.

-- Files. They should all have the same size and growth.
select name, type_desc, size * 8 / 1024 as size_mb, growth, is_percent_growth, max_size
from tempdb.sys.database_files;

-- Sessions that hold the most. Finished tasks are in the first view, running ones in the second.
select top (15) s.session_id, e.login_name, e.program_name, e.status,
       (s.user_objects_alloc_page_count - s.user_objects_dealloc_page_count + coalesce(t.user_pages, 0)) * 8 / 1024 as temp_tables_mb,
       (s.internal_objects_alloc_page_count - s.internal_objects_dealloc_page_count + coalesce(t.internal_pages, 0)) * 8 / 1024 as sorts_mb
from tempdb.sys.dm_db_session_space_usage as s
join sys.dm_exec_sessions as e on e.session_id = s.session_id
left join (select session_id,
                  sum(user_objects_alloc_page_count - user_objects_dealloc_page_count) as user_pages,
                  sum(internal_objects_alloc_page_count - internal_objects_dealloc_page_count) as internal_pages
           from tempdb.sys.dm_db_task_space_usage group by session_id) as t on t.session_id = s.session_id
where e.is_user_process = 1
order by s.user_objects_alloc_page_count + s.internal_objects_alloc_page_count
         + coalesce(t.user_pages, 0) + coalesce(t.internal_pages, 0) desc;

-- Oldest open transactions on the server.
select top (10) a.transaction_id, a.name, a.transaction_begin_time, s.session_id, e.login_name, e.program_name, e.status
from sys.dm_tran_active_transactions as a
join sys.dm_tran_session_transactions as s on s.transaction_id = a.transaction_id
join sys.dm_exec_sessions as e on e.session_id = s.session_id
order by a.transaction_begin_time;
