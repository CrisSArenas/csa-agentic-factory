-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which steps of one query take the time, and is the work even?
-- Reads only. Provisioned and Serverless. Replace 123456 with a query_id from script 2.
-- Skewness goes from 0 to 100. The higher, the more one slice works alone.
-- Duration is recorded for the whole segment, so steps of one segment show the same number. Do not add them up.
select
    child_query_sequence,
    stream_id,
    segment_id,
    step_id,
    trim(step_name)                                             as step_name,
    trim(table_name)                                            as table_name,
    round(duration / 1000000.0, 2)                              as segment_seconds,
    input_rows,
    output_rows,
    blocks_read,
    is_rrscan                                                   as skipped_blocks_by_sort_key,
    data_skewness,
    time_skewness,
    spilled_block_local_disk,
    spilled_block_remote_disk,
    trim(alert)                                                 as alert
from sys_query_detail
where query_id = 123456
  and step_id >= 0
order by segment_seconds desc, child_query_sequence, stream_id, segment_id, step_id
limit 100;
