-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which settings that matter for speed differ from the default, and where do they come from?
-- Reads only. Values from the file are hidden without pg_read_all_settings.
select name, current_setting(name) as value, boot_val as built_in_default, unit, source, context,
       pending_restart
from pg_settings
where name in ('shared_buffers', 'effective_cache_size', 'work_mem', 'hash_mem_multiplier',
               'maintenance_work_mem', 'autovacuum_work_mem', 'random_page_cost', 'effective_io_concurrency',
               'default_statistics_target', 'max_wal_size', 'checkpoint_timeout', 'max_connections',
               'max_parallel_workers_per_gather', 'jit', 'io_method', 'track_io_timing',
               'plan_cache_mode', 'enable_partitionwise_join', 'temp_file_limit')
   or (name like 'enable\_%' and setting = 'off' and boot_val = 'on')
order by source = 'default', name;
-- context = postmaster: needs a restart. sighup: reload. user: can be set for one session.
-- enable_% that is off for the whole server is nearly always an old emergency repair. Ask who set it.

-- Settings for one role or one database. They win over the file, and people forget them.
select coalesce(d.datname, 'all databases') as database, coalesce(r.rolname, 'all roles') as role, s.setconfig
from pg_db_role_setting as s
left join pg_database as d on d.oid = s.setdatabase
left join pg_roles as r on r.oid = s.setrole;

-- Sorts and hashes that did not fit into memory, for each database.
select datname, temp_files, pg_size_pretty(temp_bytes) as temp_written, stats_reset
from pg_stat_database
where temp_files > 0
order by temp_bytes desc;
