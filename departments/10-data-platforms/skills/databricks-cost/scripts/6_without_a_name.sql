-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which part of the cost cannot be given to a team, because the tag is missing?
-- Reads only. Needs: SELECT on system.billing. Parameter: tag_key, for example team
-- List prices in USD. Some products cannot carry a tag at all. Give them to the platform team.
with priced as (
    select
        u.workspace_id,
        u.billing_origin_product,
        u.custom_tags[:tag_key]                             as tag_value,
        u.usage_quantity * p.pricing.effective_list.default as cost
    from system.billing.usage u
    left join system.billing.list_prices p
        on  p.sku_name = u.sku_name
        and p.cloud = u.cloud
        and p.currency_code = 'USD'
        and u.usage_start_time >= p.price_start_time
        and (p.price_end_time is null or u.usage_start_time < p.price_end_time)
    where u.usage_date between current_date() - interval 31 days and current_date() - interval 2 days
)
select
    workspace_id,
    billing_origin_product,
    round(sum(cost), 0)                                                                     as list_cost,
    round(sum(case when tag_value is null then cost else 0 end), 0)                         as cost_without_tag,
    round(100 * sum(case when tag_value is null then cost else 0 end) / nullif(sum(cost), 0), 0) as percent_without_tag
from priced
group by workspace_id, billing_origin_product
order by cost_without_tag desc
limit 50;
