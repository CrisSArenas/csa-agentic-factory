-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which products cost the most, and what grew?
-- Reads only. Needs: SELECT on system.billing. List prices in USD, without your discount and without the cloud bill.
-- Ends two days ago, because rows arrive late. Negative rows are corrections and must stay in the sum.
with priced as (
    select
        u.usage_date,
        u.billing_origin_product,
        u.usage_quantity,
        u.usage_quantity * p.pricing.effective_list.default as cost,
        p.sku_name is null                                  as has_no_price
    from system.billing.usage u
    left join system.billing.list_prices p
        on  p.sku_name = u.sku_name
        and p.cloud = u.cloud
        and p.currency_code = 'USD'
        and u.usage_start_time >= p.price_start_time
        and (p.price_end_time is null or u.usage_start_time < p.price_end_time)
    where u.usage_date between current_date() - interval 61 days and current_date() - interval 2 days
)
select
    billing_origin_product,
    round(sum(case when usage_date >= current_date() - interval 31 days then cost else 0 end), 0) as last_30_days,
    round(sum(case when usage_date <  current_date() - interval 31 days then cost else 0 end), 0) as days_31_to_60,
    round(sum(case when usage_date >= current_date() - interval 31 days then cost else -cost end), 0) as change,
    count_if(has_no_price)                                                                        as rows_without_price
from priced
group by billing_origin_product
order by last_30_days desc;
