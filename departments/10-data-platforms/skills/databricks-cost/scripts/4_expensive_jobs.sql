-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which jobs cost the most, what does one run cost, and in which mode do they run?
-- Reads only. Needs: SELECT on system.billing and system.lakeflow. Names cover this cloud region only.
-- Jobs on all-purpose compute and work on SQL warehouses are NOT here. See scripts 2 and 3.
with cost as (
    select
        u.workspace_id,
        u.usage_metadata.job_id                                                as job_id,
        max(u.usage_metadata.job_name)                                         as job_name,
        max(u.identity_metadata.run_as)                                        as run_as,
        count(distinct u.usage_metadata.job_run_id)                            as runs,
        sum(u.usage_quantity)                                                  as dbus,
        sum(u.usage_quantity * p.pricing.effective_list.default)               as list_cost,
        array_join(collect_set(coalesce(u.product_features.performance_target, 'classic')), ', ') as modes
    from system.billing.usage u
    left join system.billing.list_prices p
        on  p.sku_name = u.sku_name
        and p.cloud = u.cloud
        and p.currency_code = 'USD'
        and u.usage_start_time >= p.price_start_time
        and (p.price_end_time is null or u.usage_start_time < p.price_end_time)
    where u.billing_origin_product = 'JOBS'
      and u.usage_metadata.job_id is not null
      and u.usage_date between current_date() - interval 31 days and current_date() - interval 2 days
    group by u.workspace_id, u.usage_metadata.job_id
),
names as (
    select workspace_id, job_id, name
    from system.lakeflow.jobs
    qualify row_number() over (partition by workspace_id, job_id order by change_time desc) = 1
)
select
    c.workspace_id,
    c.job_id,
    coalesce(c.job_name, n.name)                as job_name,
    c.run_as,
    c.runs,
    round(c.dbus, 0)                            as dbus,
    round(c.list_cost, 0)                       as list_cost,
    round(c.list_cost / nullif(c.runs, 0), 2)   as cost_per_run,
    c.modes
from cost c
left join names n on n.workspace_id = c.workspace_id and n.job_id = c.job_id
order by c.list_cost desc
limit 50;
