-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which clusters for people are on, but have almost nothing to do?
-- Reads only. Needs: SELECT on system.billing and system.compute. Cluster tables cover this cloud region only.
-- "At rest" = all machines of the cluster use less than 5% processor in that minute. This is a rule of thumb.
-- Machines that ran for less than 10 minutes may be missing. Serverless and warehouses are not in this list.
with cost as (
    select
        u.workspace_id,
        u.usage_metadata.cluster_id                              as cluster_id,
        sum(u.usage_quantity)                                    as dbus,
        sum(u.usage_quantity * p.pricing.effective_list.default) as list_cost
    from system.billing.usage u
    left join system.billing.list_prices p
        on  p.sku_name = u.sku_name
        and p.cloud = u.cloud
        and p.currency_code = 'USD'
        and u.usage_start_time >= p.price_start_time
        and (p.price_end_time is null or u.usage_start_time < p.price_end_time)
    where u.billing_origin_product = 'ALL_PURPOSE'
      and u.usage_date between current_date() - interval 31 days and current_date() - interval 2 days
    group by u.workspace_id, u.usage_metadata.cluster_id
),
minutes as (
    select
        workspace_id,
        cluster_id,
        date_trunc('minute', start_time)              as minute,
        max(cpu_user_percent + cpu_system_percent)    as busiest_machine
    from system.compute.node_timeline
    where start_time >= current_date() - interval 31 days
      and start_time <  current_date() - interval 1 day
    group by workspace_id, cluster_id, date_trunc('minute', start_time)
),
activity as (
    select
        workspace_id,
        cluster_id,
        count(*) / 60                                       as hours_on,
        100 * count_if(busiest_machine < 5) / count(*)      as percent_at_rest
    from minutes
    group by workspace_id, cluster_id
),
settings as (
    select workspace_id, cluster_id, cluster_name, owned_by, auto_termination_minutes
    from system.compute.clusters
    qualify row_number() over (partition by workspace_id, cluster_id order by change_time desc) = 1
)
select
    c.workspace_id,
    c.cluster_id,
    s.cluster_name,
    s.owned_by,
    s.auto_termination_minutes,
    round(a.hours_on, 0)                                as hours_on,
    round(a.percent_at_rest, 0)                         as percent_at_rest,
    round(c.dbus, 0)                                    as dbus,
    round(c.list_cost, 0)                               as list_cost,
    round(c.list_cost * a.percent_at_rest / 100, 0)     as cost_at_rest_estimate
from cost c
left join activity a on a.workspace_id = c.workspace_id and a.cluster_id = c.cluster_id
left join settings s on s.workspace_id = c.workspace_id and s.cluster_id = c.cluster_id
order by c.list_cost desc
limit 50;
