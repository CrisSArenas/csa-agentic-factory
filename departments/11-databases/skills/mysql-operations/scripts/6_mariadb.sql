-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: the same first look, on MariaDB.
-- Reads only. Needs: PROCESS. The performance schema is off by default there, so this uses other sources.
select version() as version, @@hostname as host, @@read_only as read_only,
       @@gtid_current_pos as gtid_position, @@binlog_format as binlog_format,
       @@innodb_flush_log_at_trx_commit as flush_at_commit, @@sync_binlog as sync_binlog,
       @@performance_schema as performance_schema_on;

-- Who waits for a row lock, and who holds it?
select w.trx_mysql_thread_id as waiting_pid, left(w.trx_query, 80) as waiting_query,
       timestampdiff(second, w.trx_wait_started, now()) as waits_seconds,
       b.trx_mysql_thread_id as blocking_pid, b.trx_started as blocker_since,
       b.trx_rows_modified, left(b.trx_query, 80) as blocker_query
from information_schema.innodb_lock_waits as l
join information_schema.innodb_trx as w on w.trx_id = l.requesting_trx_id
join information_schema.innodb_trx as b on b.trx_id = l.blocking_trx_id
order by waits_seconds desc;

-- Oldest open transactions, and what their sessions do.
select t.trx_mysql_thread_id as pid, t.trx_started, t.trx_rows_modified, p.user, p.host, p.command, p.time, p.state
from information_schema.innodb_trx as t
left join information_schema.processlist as p on p.id = t.trx_mysql_thread_id
order by t.trx_started
limit 20;

-- Sessions that wait for a metadata lock.
select id, user, host, db, time, state, left(info, 100) as statement_text
from information_schema.processlist
where state like 'Waiting for%lock%'
order by time desc;

show all slaves status;
