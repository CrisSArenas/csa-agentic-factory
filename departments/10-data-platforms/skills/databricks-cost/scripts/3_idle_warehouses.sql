-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which SQL warehouses were billed in hours in which nobody asked anything?
-- Reads only. Needs: SELECT on system.billing, system.query and system.compute. Query history covers this region only.
-- The result is the LOWEST possible waste: an hour with one short query counts as a used hour.
with billed as (
    select
        u.workspace_id,
        u.usage_metadata.warehouse_id                            as warehouse_id,
        date_trunc('hour', u.usage_start_time)                   as hour,
        sum(u.usage_quantity * p.pricing.effective_list.default) as list_cost
    from system.billing.usage u
    left join system.billing.list_prices p
        on  p.sku_name = u.sku_name
        and p.cloud = u.cloud
        and p.currency_code = 'USD'
        and u.usage_start_time >= p.price_start_time
        and (p.price_end_time is null or u.usage_start_time < p.price_end_time)
    where u.usage_metadata.warehouse_id is not null
      and u.usage_date between current_date() - interval 31 days and current_date() - interval 2 days
    group by u.workspace_id, u.usage_metadata.warehouse_id, date_trunc('hour', u.usage_start_time)
),
asked as (
    select workspace_id, warehouse_id, hour, count(*) as queries
    from (
        select
            workspace_id,
            compute.warehouse_id as warehouse_id,
            explode(sequence(date_trunc('hour', start_time),
                             date_trunc('hour', coalesce(end_time, start_time)),
                             interval 1 hour)) as hour
        from system.query.history
        where start_time >= current_date() - interval 32 days
          and compute.warehouse_id is not null
    )
    group by workspace_id, warehouse_id, hour
),
settings as (
    select workspace_id, warehouse_id, warehouse_name, warehouse_type, warehouse_size, max_clusters, auto_stop_minutes
    from system.compute.warehouses
    qualify row_number() over (partition by workspace_id, warehouse_id order by change_time desc) = 1
)
select
    b.workspace_id,
    b.warehouse_id,
    s.warehouse_name,
    s.warehouse_type,
    s.warehouse_size,
    s.max_clusters,
    s.auto_stop_minutes,
    count(*)                                                                as billed_hours,
    count_if(q.queries is null)                                             as hours_without_query,
    count_if(q.queries <= 2)                                                as hours_with_1_or_2_queries,
    round(sum(b.list_cost), 0)                                              as list_cost,
    round(sum(case when q.queries is null then b.list_cost else 0 end), 0)  as cost_without_query
from billed b
left join asked q
    on q.workspace_id = b.workspace_id and q.warehouse_id = b.warehouse_id and q.hour = b.hour
left join settings s
    on s.workspace_id = b.workspace_id and s.warehouse_id = b.warehouse_id
group by all
order by cost_without_query desc, list_cost desc
limit 50;
