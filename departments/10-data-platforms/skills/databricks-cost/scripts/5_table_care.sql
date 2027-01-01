-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: for which tables does predictive optimization use the most DBUs, and for what?
-- Reads only. Needs: SELECT on system.storage.predictive_optimization_operations_history. Covers this cloud region.
-- The DBUs in this table are an estimate. The bill is in system.billing.usage, product PREDICTIVE_OPTIMIZATION.
-- One table with most of the DBUs is normally rewritten too often. Repair the writing job, not this service.
select
    concat_ws('.', catalog_name, schema_name, table_name)                        as table_full_name,
    operation_type,
    count(*)                                                                     as operations,
    count_if(operation_status like 'FAILED%')                                    as failed,
    round(sum(usage_quantity), 1)                                                as estimated_dbus,
    round(100 * sum(usage_quantity) / sum(sum(usage_quantity)) over (), 1)       as percent_of_all
from system.storage.predictive_optimization_operations_history
where start_time >= current_date() - interval 31 days
  and start_time <  current_date() - interval 1 day
group by catalog_name, schema_name, table_name, operation_type
order by estimated_dbus desc
limit 50;
