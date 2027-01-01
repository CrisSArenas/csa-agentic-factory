---
name: sql-tuning
description: "Makes a slow or expensive query faster and proves that the result did not change. Use when a query, report or dashboard is slow or costs too much."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# SQL tuning

## When to use

- A real person or bill is suffering. Do not tune queries nobody waits for.

## Steps

1. Save the baseline: result, time, data read.
2. Get the plan with `EXPLAIN`, or `EXPLAIN ANALYZE` where it is safe. It runs the query.
3. Look for the largest gap between expected and real rows, and for the step that reads the most.
4. Reduce work in this order: fewer rows, fewer columns, fewer joins, fewer repeats, then indexes.
5. Change one thing and measure again, three times.
6. Compare the results with the query below.
7. Write down what helped and why.

## Same result?

```sql
(select * from old_result except all select * from new_result)
union all
(select * from new_result except all select * from old_result);
-- must return no rows
```

## Common causes

| You see | Try |
|---|---|
| A function around a filtered column | Filter on the plain column |
| Far more rows after a join | Join on the full key, or group first |
| `select distinct` to hide duplicates | Fix the join that creates them |
| Filter on a partition column is missing | Add it |
| The same query for every item in a loop | One query for all items |

## Done when

- It is faster with real data sizes, and the results are the same.

## Common mistakes

- Testing with a hundred rows.
- Adding an index for each query until writes become slow.
- Forgetting the plan may change when the data grows.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
