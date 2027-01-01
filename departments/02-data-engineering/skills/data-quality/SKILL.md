---
name: data-quality
description: "Adds checks that catch missing, late, duplicate or wrong data before people use it. Use when publishing a table, or after a wrong number reached someone."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Data quality

## When to use

- People or models make decisions with this data.
- A number was wrong and nobody noticed for a while.

## Steps

1. Ask what would hurt most if it were wrong. Check that first.
2. Measure what is normal: count per day, share of empty values, usual range.
3. Write checks from the table below.
4. Choose for each: **stop** the publishing, or **warn**.
5. Give each check an owner and a first action.
6. Break the data on purpose in a copy, and see the check fail.
7. Remove checks that only make noise.

## Checks that find most problems

| Problem | Check |
|---|---|
| Missing | Row count against a normal day |
| Late | Age of the newest row |
| Duplicate | Key is unique |
| Broken link | Every order has a customer |
| Impossible | Price below zero, date in the future |
| Silent change | New or lost values in a category |
| Wrong total | Sum matches the source system |

## Done when

- Each important promise has a check that you have seen fail.
- An alert tells a person what to do.

## Common mistakes

- Checking only that values are not empty.
- Fixed limits that are wrong every holiday.
- Alerts into a channel nobody reads.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
