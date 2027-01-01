-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: what does Redshift itself propose, and what did it already change?
-- Reads only. Needs: superuser, or the role sys:monitor. Only for the connected database.
-- This script runs none of the proposed commands. They rebuild tables, so they need a yes from the owner.

-- 1. Open proposals. Lines with the same group belong together. Apply all of them, or none.
select
    trim(type)                                                  as kind,
    group_id,
    table_id,
    trim(ddl)                                                   as proposed_command,
    auto_eligible                                               as redshift_will_do_it_alone
from svv_alter_table_recommendations
order by group_id, table_id;

-- 2. What the automation did in the last 7 days.
select
    event_time,
    table_id,
    trim(alter_table_type)                                      as kind,
    trim(status)                                                as status,
    trim(alter_from)                                            as before
from sys_auto_table_optimization
where event_time >= dateadd(day, -7, getdate())
order by event_time desc
limit 200;

-- 3. Vacuum in the last 7 days: does the automatic one do its work?
select
    trim(schema_name)                                           as schema_name,
    trim(table_name)                                            as table_name,
    vacuum_type,
    is_automatic,
    count(*)                                                    as runs,
    sum(reclaimed_rows)                                         as reclaimed_rows,
    round(sum(duration) / 60000000.0, 1)                        as minutes,
    max(start_time)                                             as last_start
from sys_vacuum_history
where start_time >= dateadd(day, -7, getdate())
group by 1, 2, 3, 4
order by minutes desc
limit 100;
