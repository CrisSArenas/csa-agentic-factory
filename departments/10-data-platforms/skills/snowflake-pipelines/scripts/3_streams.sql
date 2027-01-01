-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which streams are close to losing their changes?
-- Reads only. Needs: database role SNOWFLAKE.OBJECT_VIEWER. The view is up to 2 hours late.
-- STALE_AFTER is a forecast. A stream can still work for a short time after it. Do not rely on that.
select
    stream_catalog || '.' || stream_schema || '.' || stream_name  as stream_name_full,
    table_name                                                    as source_object,
    mode,
    owner,
    stale_after,
    datediff(hour, current_timestamp(), stale_after)              as hours_left,
    case
        when stale_after is null                              then 'cannot be calculated: source gone or no access'
        when stale_after < current_timestamp()                then 'probably stale: check now'
        when stale_after < dateadd(day, 3, current_timestamp()) then 'read it within 3 days'
        else 'fine'
    end                                                           as what_to_do
from snowflake.account_usage.streams
where deleted is null
order by stale_after nulls first
limit 200;
