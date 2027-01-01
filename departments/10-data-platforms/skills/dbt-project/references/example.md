# Example: ten percent of the orders are missing

*The company and the numbers are made up. The method and the arithmetic are real.*

## 1. The question

> "Since Monday, revenue in the dashboard is lower than in the shop system. All dbt tests are green. Did last Friday's release break something?"

The project has dbt v2, 140 models and one job each hour. The mart is `fct_orders`, an incremental model:

```sql
{{ config(materialized='incremental', incremental_strategy='merge', unique_key='order_id') }}

select order_id, region, ordered_at, loaded_at, amount
from {{ ref('stg_shop__orders') }}
{% if is_incremental() %}
where ordered_at > (select max(ordered_at) from {{ this }})
{% endif %}
```

## 2. Measure first

Today is Thursday. We compare the closed days with the raw table:

| Day | Raw rows | In the mart | Missing |
|---|---|---|---|
| Friday before | 12,250 | 12,250 | 0 |
| Monday | 12,400 | 11,160 | 1,240 |
| Tuesday | 12,100 | 10,890 | 1,210 |
| Wednesday | 12,650 | 11,385 | 1,265 |
| Monday to Wednesday | 37,150 | 33,435 | 3,715 |

Exactly 10% each day. And the tests are right in their way: the 33,435 rows are unique and not null.

## 3. Three possible causes

| Cause | If true, I would see | Found |
|---|---|---|
| The release on Friday changed a join | The old and the new SQL give different counts for Monday | **No.** Both give 12,400 in the development schema |
| A filter in staging | The rows are missing in `stg_shop__orders` too | No, 12,400 are there |
| Rows arrive late | Missing rows were loaded later than newer ones | **Yes** |

The release was the favorite idea of everybody, because of the date. Step one cost ten minutes and ended that discussion. If we had gone back to the old version, nothing would have changed.

The third question, asked of the data:

```sql
select region, count(*) as missing_rows,
       min(loaded_at - ordered_at) as fastest, max(loaded_at - ordered_at) as slowest
from analytics.stg_shop__orders s
where ordered_at >= date '2026-11-02' and ordered_at < date '2026-11-05'
  and not exists (select 1 from analytics.fct_orders f where f.order_id = s.order_id)
group by region;
```

```
region   missing_rows   fastest    slowest
north           3,715   02:10:04   03:41:37
```

All missing rows are from one region. On Monday, the north moved to a new loader that delivers about three hours later. But `max(ordered_at)` had already moved on, because the south is always on time. So the late rows were never "new".

**Cause in one sentence:** the filter used the time of the order, although lateness is a matter of loading.

## 4. The repair

Not chosen: "look back three hours on `ordered_at`". It would work until a loader stops for a day.

```sql
{% if is_incremental() %}
where loaded_at >= (
    select {{ dbt.dateadd('day', -var('lookback_days', 3), 'max(loaded_at)') }} from {{ this }}
)
{% endif %}
```

Three days, because the loader stood still for two days in the past year. The unique key makes sure that rows we read again replace themselves. The price: each run reads about 37,000 rows instead of a few hundred. In this warehouse that is 4 seconds more.

## 5. The repair of the past

A full refresh would also work, but it reads three years and blocks the table for 25 minutes. One wider run is enough:

```
dbt build --select fct_orders+ --vars '{"lookback_days": 7}'
```

The `+` is important. `rev_daily` behind it is incremental too, and had stored the low totals. It uses the same variable. The owner said yes, and the finance team got a message before the numbers moved.

## 6. The proof

| Check | Result |
|---|---|
| Rows, Monday to Wednesday | 37,150 in raw, 37,150 in the mart |
| Amount for these days | 1,486,000.00 in both. Before the repair it was 1,337,400.00 |
| Same command again | 0 rows more, same amount |
| `rev_daily`, sum of the three days | 1,486,000.00 |

The difference of 148,600.00 is again 10%, which fits the missing rows.

## 7. So that it does not come back

- A unit test in incremental mode: the target has an order from 12:00, the input has one from 09:00 that was loaded at 12:30. Expected: the second one arrives. With the old filter this test is red.
- A data test that compares raw and mart for the last three closed days. It warns above 0.1% and fails above 1%.
- A freshness rule for the source, **per region**. One fresh region had hidden the late one.

## The report

> **Cause:** orders of the north arrive up to 3 h 42 m late since Monday. The incremental filter skipped them.
> **Effect:** 3,715 orders and 148,600.00 were missing in three days.
> **Repair:** filter on loading time with 3 days of overlap. The days since Monday are corrected.
> **Not checked:** six other incremental models have the same kind of filter. The list is attached.
> **Undo:** the former version of the model. The corrected rows can stay.

## What to notice

- The date of a release is a hint, not a proof.
- Green tests said nothing about rows that were not there.
- The repair did not stop at the first table.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
