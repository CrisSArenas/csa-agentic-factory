-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which tables have uneven rows, old statistics, or a large unsorted part?
-- Reads only. Needs: superuser, or select on svv_table_info.
-- Shows only the database you are connected to, and no empty tables.
-- skew_rows: rows on the fullest slice divided by rows on the emptiest. 1 is perfect.
-- The limits below are a rule of thumb, not official numbers.
select
    "schema"                                                    as schema_name,
    "table"                                                     as table_name,
    diststyle,
    sortkey1,
    round(size / 1024.0, 1)                                     as gb,
    tbl_rows,
    skew_rows,
    unsorted                                                    as unsorted_percent,
    vacuum_sort_benefit,
    stats_off,
    round(100.0 * (tbl_rows - estimated_visible_rows) / nullif(tbl_rows, 0), 1) as deleted_percent,
    case
        when stats_off > 20                          then 'old statistics: analyze'
        when skew_rows > 4 and size > 10240          then 'uneven rows: look at the distribution key'
        when vacuum_sort_benefit > 20                then 'sorting would help the real queries'
        when size > 102400 and sortkey1 is null      then 'large, and no sort key'
        when diststyle like 'ALL%' and size > 10240  then 'large table on every node'
        else ''
    end                                                         as look_at
from svv_table_info
order by size desc
limit 200;
