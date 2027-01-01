-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: how much of this table is really empty or dead?
-- Reads only, but it READS MUCH OF THE TABLE. Use a quiet hour for large ones.
-- Needs: the extension pgstattuple, and the role pg_stat_scan_tables (part of pg_monitor).
-- Run: psql -v table=public.orders -f 5_bloat_of_one_table.sql
select pg_size_pretty(table_len)            as table_size,
       round(scanned_percent::numeric, 1)   as scanned_percent,
       round(dead_tuple_percent::numeric, 1) as dead_percent,
       round(approx_free_percent::numeric, 1) as free_percent,
       pg_size_pretty(approx_free_space::bigint) as free_space
from pgstattuple_approx(:'table'::regclass);

-- B-tree indexes of the same table. A fresh index has a leaf density near its fillfactor (90 by default).
select i.indexrelid::regclass as index_name,
       pg_size_pretty(pg_relation_size(i.indexrelid)) as size,
       round(s.avg_leaf_density::numeric, 1) as leaf_density,
       round(s.leaf_fragmentation::numeric, 1) as leaf_fragmentation
from pg_index as i
join pg_class as c on c.oid = i.indexrelid
join pg_am as m on m.oid = c.relam and m.amname = 'btree'
cross join lateral pgstatindex(i.indexrelid::regclass) as s
where i.indrelid = :'table'::regclass
  and i.indisvalid
order by pg_relation_size(i.indexrelid) desc;
-- Some free space is normal and useful. The next updates use it.
