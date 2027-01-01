---
name: data-model
description: "Designs tables that answer real questions and are hard to misread. Use when creating tables, adding a source or fixing reports that disagree."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Data model

## When to use

- New tables, or a big change to existing ones.
- The same word means different things in different reports.

## Steps

1. Collect the top five questions the data must answer.
2. For each table finish this sentence: "One row is one ...". If you need the word "or", make two tables.
3. Split into **things** (customer, product) and **events** (order placed, payment made).
4. Choose a key for each table and prove it is unique with a query.
5. Decide for each thing if you keep history.
6. Define shared numbers once, in one place: what counts as revenue, as active, as new.
7. Name things plainly: `ordered_at`, `amount_usd`, `is_active`.
8. Write the five queries. If they are hard, change the model.

## Key check

```sql
select customer_id, count(*) as copies
from customers
group by customer_id
having count(*) > 1 or customer_id is null;
-- must return no rows
```

## Keeping history

| You need | Do |
|---|---|
| Only the value today | Overwrite |
| The value at the time of an event | Save it on the event |
| All values over time | One row per version, with `valid_from` and `valid_to` |

## Done when

- Each table has its one-row sentence, a tested key and an owner.
- The top five questions are short queries.

## Common mistakes

- Copying the source system's tables and calling it a model.
- Times without a time zone, amounts without a currency.
- One giant table with rows of several kinds.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
