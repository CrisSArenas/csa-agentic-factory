-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which queries read almost the whole table?
-- A high share is fine when the query really needs all rows. Look at its filter.
-- Reads only. Needs: GOVERNANCE_VIEWER.
select
    query_parameterized_hash,
    count(*)                                                                  as runs,
    round(100 * sum(partitions_scanned) / nullif(sum(partitions_total), 0))   as percent_read,
    round(sum(bytes_scanned) / power(1024, 4), 2)                             as read_tb,
    round(sum(execution_time) / 3600000, 1)                                   as hours,
    left(any_value(query_text), 200)                                          as example
from snowflake.account_usage.query_history
where start_time >= dateadd(day, -14, current_date)
  and start_time <  current_date
  and partitions_total > 1000
  and execution_status = 'SUCCESS'
group by query_parameterized_hash
having percent_read >= 80
order by read_tb desc
limit 25;
