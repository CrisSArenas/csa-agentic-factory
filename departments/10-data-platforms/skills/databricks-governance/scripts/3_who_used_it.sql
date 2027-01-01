-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: who read or wrote one table in the last 90 days, and with what?
-- Reads only. Needs: SELECT on system.access.table_lineage. Parameter: table_name, for example sales_prod.silver.orders
-- Lineage is only a part of the truth: renamed objects, access by path and some functions are missing.
-- "No rows" does not prove that nobody uses the table. Look at the audit log as well before you drop anything.
select
    case when lower(source_table_full_name) = lower(:table_name) then 'read' else 'written' end as how,
    created_by                                                                                  as identity,
    coalesce(entity_type, 'not known')                                                          as used_by,
    count(distinct event_date)                                                                  as days,
    count(distinct entity_id)                                                                   as different_objects,
    min(event_date)                                                                             as first_day,
    max(event_date)                                                                             as last_day
from system.access.table_lineage
where event_date >= current_date() - interval 90 days
  and (   lower(source_table_full_name) = lower(:table_name)
       or lower(target_table_full_name) = lower(:table_name))
group by all
order by how, days desc;
