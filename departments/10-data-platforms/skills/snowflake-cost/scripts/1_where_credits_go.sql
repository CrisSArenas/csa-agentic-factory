-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which services use the credits, and what grew?
-- Reads only. Needs: database role SNOWFLAKE.USAGE_VIEWER. Ends with yesterday, because the view is late.
alter session set timezone = 'UTC';

select
    service_type,
    round(sum(iff(usage_date >= dateadd(day, -30, current_date), credits_billed, 0)), 1) as last_30_days,
    round(sum(iff(usage_date <  dateadd(day, -30, current_date), credits_billed, 0)), 1) as days_31_to_60,
    round(last_30_days - days_31_to_60, 1)                                               as change,
    round(100 * ratio_to_report(last_30_days) over (), 1)                                as percent_of_total
from snowflake.account_usage.metering_daily_history
where usage_date >= dateadd(day, -60, current_date)
  and usage_date <  current_date
group by service_type
having last_30_days + days_31_to_60 > 0
order by last_30_days desc;
