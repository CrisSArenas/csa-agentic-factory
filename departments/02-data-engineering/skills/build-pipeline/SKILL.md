---
name: build-pipeline
description: "Builds a batch data pipeline that can run twice without harm and fails loudly. Use when data must be loaded or transformed on a schedule."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Build pipeline

## When to use

- Data moves from one place to another regularly.
- For data that must arrive within seconds, use the `streaming` skill.

## Steps

1. Agree on the promise: what arrives, how fresh, who uses it, who fixes it.
2. Look at real data for at least a week, including the strange days.
3. Save the raw input unchanged.
4. Make the date or batch an input of the job. Never use the current time in the logic.
5. Transform in small steps with names.
6. Replace the whole piece for that date, or merge by key. Then a second run changes nothing.
7. Check before you publish: counts, keys, totals.
8. Publish in one step, so that readers never see half the data.
9. Add alerts for failed, late and strangely small or large loads.

## Safe to run twice

```sql
begin;
delete from daily_sales where sale_date = :run_date;
insert into daily_sales
select sale_date, store_id, sum(amount_usd)
from clean_sales
where sale_date = :run_date
group by sale_date, store_id;
commit;
```

## Done when

- Running the same date twice gives exactly the same table.
- Rows in = rows out + rows rejected.
- A broken input stops the job with a clear message.

## Common mistakes

- "Insert only" jobs that duplicate after a retry.
- Skipping bad rows without counting them.
- A green job that loaded zero rows.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
