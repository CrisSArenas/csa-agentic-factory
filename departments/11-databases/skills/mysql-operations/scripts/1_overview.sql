-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: what is this server, is it safe against a crash, and does the working data fit into memory?
-- Reads only. MySQL 8.4 and 9.7. On MariaDB use 6_mariadb.sql.
select version() as version, @@hostname as host, @@read_only as read_only, @@super_read_only as super_read_only,
       @@gtid_mode as gtid_mode, @@binlog_format as binlog_format;

-- 1 and 1 mean: a committed change survives a crash of the machine.
select @@innodb_flush_log_at_trx_commit as flush_at_commit, @@sync_binlog as sync_binlog,
       @@transaction_isolation as isolation, @@sql_mode as sql_mode;

select round(@@innodb_buffer_pool_size / 1024 / 1024 / 1024, 1)    as buffer_pool_gb,
       round(@@innodb_redo_log_capacity / 1024 / 1024, 0)          as redo_mb,
       @@innodb_lock_wait_timeout as row_lock_wait_s, @@lock_wait_timeout as metadata_lock_wait_s,
       @@max_connections as max_connections, @@long_query_time as slow_after_s, @@slow_query_log as slow_log_on;

-- Counters since the start. Run it twice, 10 minutes apart, and compare the difference.
select variable_name, variable_value
from performance_schema.global_status
where variable_name in ('Uptime', 'Threads_connected', 'Threads_running', 'Max_used_connections',
      'Connection_errors_max_connections', 'Innodb_buffer_pool_read_requests', 'Innodb_buffer_pool_reads',
      'Innodb_buffer_pool_wait_free', 'Innodb_log_waits', 'Innodb_row_lock_waits', 'Innodb_row_lock_time_avg',
      'Created_tmp_disk_tables', 'Created_tmp_tables')
order by variable_name;

-- Undo that cannot be cleaned. A number that only grows: an old transaction is open. See 2_locks.sql.
select name, count as history_list_length
from information_schema.innodb_metrics
where name = 'trx_rseg_history_len';
