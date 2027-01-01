-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: who waits, for which lock, and who holds it?
-- Reads only. MySQL 8.4 and 9.7. Needs: PROCESS, and read access to sys and performance_schema.

-- A. Row locks. blocking_query is NULL when the blocker sits idle in an open transaction.
select wait_age_secs, locked_table_schema, locked_table_name, locked_index,
       waiting_pid, left(waiting_query, 80) as waiting_query,
       blocking_pid, blocking_trx_age, blocking_trx_rows_modified, left(blocking_query, 80) as blocking_query
from sys.innodb_lock_waits
order by wait_age_secs desc;

-- B. Metadata locks. This is what stands behind "Waiting for table metadata lock".
select object_schema, object_name, waiting_pid, waiting_lock_type, waiting_query_secs,
       left(waiting_query, 80) as waiting_query,
       blocking_pid, blocking_account, blocking_lock_type
from sys.schema_table_lock_waits
where waiting_pid <> blocking_pid
order by waiting_query_secs desc;

-- C. Oldest open transactions, also those that wait for nothing. They stop cleanup and hold locks.
select t.trx_mysql_thread_id as pid, t.trx_state, t.trx_started,
       timestampdiff(second, t.trx_started, now()) as open_seconds,
       t.trx_rows_modified, t.trx_rows_locked, t.trx_isolation_level,
       p.user, p.host, p.command, p.time as seconds_in_this_state, left(p.info, 80) as running_now
from information_schema.innodb_trx as t
left join performance_schema.processlist as p on p.id = t.trx_mysql_thread_id
order by t.trx_started
limit 20;
