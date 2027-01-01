-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which tables are read from start to end, have old statistics, or cannot do cheap updates?
-- Reads only. Needs: nothing special for your own tables. Counters run since the last reset.
select relid::regclass                                                   as table_name,
       pg_size_pretty(pg_relation_size(relid))                           as table_size,
       n_live_tup,
       seq_scan,
       seq_tup_read / nullif(seq_scan, 0)                                as rows_per_seq_scan,
       idx_scan,
       n_mod_since_analyze,
       round(100.0 * n_mod_since_analyze / nullif(n_live_tup, 0), 1)     as changed_percent,
       greatest(last_analyze, last_autoanalyze)                          as last_statistics,
       n_tup_upd,
       round(100.0 * n_tup_hot_upd / nullif(n_tup_upd, 0), 1)            as hot_percent
from pg_stat_user_tables
where pg_relation_size(relid) > 10 * 1024 * 1024
order by seq_tup_read desc
limit 30;
-- Many seq scans on a small table are fine. Many on a large one need a look at the query.
-- hot_percent low with many updates: each update also writes to every index.

-- Columns where the planner guesses wrong most often: many different values, and its number is an estimate.
-- A negative n_distinct is a share of the rows. A positive one is a fixed number.
select s.schemaname, s.tablename, s.attname, s.n_distinct, s.null_frac, s.correlation,
       a.attstattarget as own_target
from pg_stats as s
join pg_namespace as n on n.nspname = s.schemaname
join pg_class as c on c.relnamespace = n.oid and c.relname = s.tablename
join pg_attribute as a on a.attrelid = c.oid and a.attname = s.attname
where s.schemaname not in ('pg_catalog', 'information_schema')
  and s.n_distinct > 1000
  and c.reltuples > 1000000
order by c.reltuples desc
limit 30;
