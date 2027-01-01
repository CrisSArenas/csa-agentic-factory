-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which tables have no primary key, and which indexes cost writes for nothing?
-- Reads only. MySQL 8.4 and 9.7.

-- A. InnoDB tables without a primary key. They make row-based replication slow.
select t.table_schema, t.table_name, t.table_rows,
       round((t.data_length + t.index_length) / 1024 / 1024, 0) as size_mb
from information_schema.tables as t
left join information_schema.table_constraints as c
       on c.table_schema = t.table_schema and c.table_name = t.table_name and c.constraint_type = 'PRIMARY KEY'
where t.table_type = 'BASE TABLE' and t.engine = 'InnoDB' and c.constraint_name is null
  and t.table_schema not in ('mysql', 'sys', 'performance_schema', 'information_schema')
order by t.data_length desc;

-- B. Largest tables. table_rows is an estimate. Free space is a hint, not a promise.
select table_schema, table_name, engine, row_format, table_rows,
       round(data_length / 1024 / 1024, 0) as data_mb, round(index_length / 1024 / 1024, 0) as index_mb,
       round(data_free / 1024 / 1024, 0) as free_mb
from information_schema.tables
where table_type = 'BASE TABLE' and table_schema not in ('mysql', 'sys', 'performance_schema', 'information_schema')
order by data_length + index_length desc
limit 25;

-- C. Not used since the start. Check the uptime, and every replica, before you believe it.
select u.object_schema, u.object_name, u.index_name
from sys.schema_unused_indexes as u;

-- D. Covered by another index.
select table_schema, table_name, redundant_index_name, redundant_index_columns,
       dominant_index_name, dominant_index_columns
from sys.schema_redundant_indexes;

-- E. How many instant column changes are used up? Limit: 255 from MySQL 9.1, and 64 before.
select name, total_row_versions
from information_schema.innodb_tables
where total_row_versions > 0
order by total_row_versions desc
limit 20;
