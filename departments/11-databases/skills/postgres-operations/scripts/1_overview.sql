-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: what is this server, and is anything close to a limit?
-- Reads only. Needs: pg_monitor to see all sessions. Works on 15 to 19.
select current_setting('server_version')   as version,
       pg_is_in_recovery()                 as is_standby,
       pg_postmaster_start_time()          as started,
       current_setting('data_checksums')   as checksums,
       current_setting('max_connections')  as max_connections,
       current_setting('superuser_reserved_connections') as reserved_for_superuser;

-- Sessions by state. "idle in transaction" is the one that hurts.
select coalesce(state, backend_type)                   as state,
       count(*)                                        as sessions,
       max(now() - xact_start)                         as oldest_transaction,
       max(now() - state_change)                       as longest_in_this_state
from pg_stat_activity
where pid <> pg_backend_pid()
group by 1
order by 2 desc;

-- Who uses the connections?
select datname, usename, application_name, count(*) as sessions
from pg_stat_activity
where backend_type = 'client backend'
group by 1, 2, 3
order by 4 desc
limit 15;

-- Wraparound: age of the oldest transaction ID, and of the oldest multixact, for each database.
-- Autovacuum is forced at autovacuum_freeze_max_age. New writes stop near 2.1 billion.
select datname,
       age(datfrozenxid)                                                as xid_age,
       round(100.0 * age(datfrozenxid) / 2147483648, 1)                 as percent_of_limit,
       mxid_age(datminmxid)                                             as multixact_age,
       current_setting('autovacuum_freeze_max_age')                     as forced_vacuum_at,
       pg_size_pretty(pg_database_size(oid))                            as size
from pg_database
where datallowconn
order by 2 desc;
