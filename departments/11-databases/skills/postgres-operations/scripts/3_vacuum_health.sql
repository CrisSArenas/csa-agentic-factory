-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: does vacuum keep up, and if not, what holds it back?
-- Reads only. Needs: pg_monitor. Run it in each database, because tables are per database.

-- A. What keeps old rows alive? Large ages at the top are the cause. Vacuum cannot win against them.
select 'session' as holder, pid::text as name, age(backend_xmin) as xmin_age,
       coalesce(state, backend_type) || ', ' || coalesce(application_name, '') || ', since ' || coalesce(xact_start::text, '?') as detail
from pg_stat_activity
where backend_xmin is not null and pid <> pg_backend_pid()
union all
select 'prepared transaction', gid, age(transaction), 'since ' || prepared::text
from pg_prepared_xacts
union all
select 'replication slot', slot_name, greatest(age(xmin), age(catalog_xmin)),
       slot_type || case when active then ', active' else ', NOT ACTIVE' end
from pg_replication_slots
where xmin is not null or catalog_xmin is not null
union all
select 'standby feedback', application_name, age(backend_xmin), coalesce(client_addr::text, 'local')
from pg_stat_replication
where backend_xmin is not null
order by 3 desc nulls last
limit 15;

-- B. Tables with many dead rows, against the point where autovacuum starts.
-- The global settings are used. A table with its own settings is marked.
with s as (
    select current_setting('autovacuum_vacuum_threshold')::numeric     as base,
           current_setting('autovacuum_vacuum_scale_factor')::numeric  as factor,
           nullif(current_setting('autovacuum_vacuum_max_threshold', true)::numeric, -1) as cap   -- 18 and later
)
select t.relid::regclass                                                as table_name,
       pg_size_pretty(pg_total_relation_size(t.relid))                  as total_size,
       t.n_live_tup, t.n_dead_tup,
       round(100.0 * t.n_dead_tup / nullif(t.n_live_tup + t.n_dead_tup, 0), 1) as dead_percent,
       round(least(s.base + s.factor * greatest(c.reltuples, 0)::numeric, s.cap)) as vacuum_starts_at,
       t.last_autovacuum, t.last_vacuum, t.autovacuum_count,
       c.reloptions                                                     as own_settings
from pg_stat_user_tables as t
join pg_class as c on c.oid = t.relid
cross join s
order by t.n_dead_tup desc
limit 20;

-- C. Oldest tables by transaction age, with their TOAST table.
select c.oid::regclass                                         as table_name,
       greatest(age(c.relfrozenxid), age(t.relfrozenxid))      as xid_age,
       pg_size_pretty(pg_total_relation_size(c.oid))           as total_size
from pg_class as c
left join pg_class as t on t.oid = c.reltoastrelid
where c.relkind in ('r', 'm')
order by 2 desc
limit 15;

-- D. Vacuums that run right now. Many rounds over the indexes mean too little maintenance memory.
select p.pid, p.relid::regclass as table_name, p.phase, p.index_vacuum_count,
       round(100.0 * p.heap_blks_scanned / nullif(p.heap_blks_total, 0), 1) as scanned_percent,
       now() - a.xact_start as runs_for, a.query
from pg_stat_progress_vacuum as p
join pg_stat_activity as a on a.pid = p.pid;
