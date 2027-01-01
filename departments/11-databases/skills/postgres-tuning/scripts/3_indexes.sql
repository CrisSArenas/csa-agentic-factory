-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which indexes are broken, never used or doubled?
-- Reads only. Before you drop anything: check every standby too. Each server counts only its own reads.

-- A. Broken ones. They cost writes and help nobody.
select i.indexrelid::regclass as index_name, i.indrelid::regclass as table_name,
       pg_size_pretty(pg_relation_size(i.indexrelid)) as size, i.indisready as still_written
from pg_index as i
where not i.indisvalid;

-- B. Not used since the counters were reset. Look at the date before you believe it.
select (select stats_reset from pg_stat_database where datname = current_database()) as counting_since,
       s.indexrelid::regclass as index_name, s.relid::regclass as table_name,
       s.idx_scan, pg_size_pretty(pg_relation_size(s.indexrelid)) as size
from pg_stat_user_indexes as s
join pg_index as i on i.indexrelid = s.indexrelid
where s.idx_scan = 0
  and not i.indisunique                 -- these enforce a rule, used or not
  and not i.indisreplident
  and not exists (select 1 from pg_constraint as c where c.conindid = i.indexrelid)
order by pg_relation_size(s.indexrelid) desc
limit 30;

-- C. Exactly the same definition twice.
select indrelid::regclass as table_name,
       array_agg(indexrelid::regclass order by indexrelid) as same_indexes,
       pg_size_pretty(sum(pg_relation_size(indexrelid))) as size_together
from pg_index
group by indrelid, indkey::text, indclass::text, indcollation::text, indoption::text, indisunique,
         coalesce(pg_get_expr(indexprs, indrelid), ''), coalesce(pg_get_expr(indpred, indrelid), '')
having count(*) > 1;

-- D. Foreign keys whose child table has no index that starts with the key columns.
-- Deleting a parent row then reads the whole child table.
select c.conrelid::regclass as child_table, c.conname, c.confrelid::regclass as parent_table,
       pg_size_pretty(pg_relation_size(c.conrelid)) as child_size
from pg_constraint as c
where c.contype = 'f'
  and not exists (
      select 1 from pg_index as i
      where i.indrelid = c.conrelid and i.indisvalid and i.indpred is null
        and (string_to_array(i.indkey::text, ' ')::smallint[])[1:cardinality(c.conkey)] @> c.conkey)
order by pg_relation_size(c.conrelid) desc
limit 30;
