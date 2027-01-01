-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: what runs now, who is blocked, and who is at the start of the line?
-- Reads only. Needs: VIEW SERVER PERFORMANCE STATE (2022 and later) or VIEW SERVER STATE (older).
select r.session_id, r.blocking_session_id, r.status, r.command, r.wait_type, r.wait_time as waits_ms, r.wait_resource,
       r.total_elapsed_time as elapsed_ms, r.cpu_time as cpu_ms, r.logical_reads, r.percent_complete,
       s.login_name, s.host_name, s.program_name, db_name(r.database_id) as database_name,
       substring(t.text, r.statement_start_offset / 2 + 1,
           (case r.statement_end_offset when -1 then datalength(t.text) else r.statement_end_offset end
            - r.statement_start_offset) / 2 + 1) as statement_text
from sys.dm_exec_requests as r
join sys.dm_exec_sessions as s on s.session_id = r.session_id
outer apply sys.dm_exec_sql_text(r.sql_handle) as t
where s.is_user_process = 1 and r.session_id <> @@spid
order by r.total_elapsed_time desc;

-- The root: sessions that block others and are not blocked themselves.
-- status = sleeping with open transactions: the app forgot to commit, or waits for a person.
select s.session_id as root_blocker, s.status, s.open_transaction_count, s.last_request_end_time,
       s.login_name, s.host_name, s.program_name, i.event_info as last_batch,
       (select count(*) from sys.dm_exec_requests as q where q.blocking_session_id = s.session_id) as blocks_directly
from sys.dm_exec_sessions as s
outer apply sys.dm_exec_input_buffer(s.session_id, null) as i
where s.session_id in (select blocking_session_id from sys.dm_exec_requests where blocking_session_id > 0)
  and s.session_id not in (select session_id from sys.dm_exec_requests where blocking_session_id <> 0)
order by blocks_directly desc;

-- Memory grants: who waits for memory, and who asked for far more than it uses?
select session_id, requested_memory_kb / 1024 as requested_mb, granted_memory_kb / 1024 as granted_mb,
       max_used_memory_kb / 1024 as max_used_mb, wait_time_ms, grant_time, dop
from sys.dm_exec_query_memory_grants
order by requested_memory_kb desc;
