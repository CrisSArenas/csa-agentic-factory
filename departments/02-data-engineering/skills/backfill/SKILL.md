---
name: backfill
description: "Fills or repairs old data in small, safe and repeatable batches. Use when past data must be loaded, recalculated or corrected."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Backfill

## When to use

- New logic must apply to old data.
- A bug or a missed run left holes or wrong values.

## Steps

1. Define the exact range and count the rows.
2. Save what is there now, or make sure it can be rebuilt.
3. Try one small batch. Compare before and after by hand.
4. Use the same code as the normal pipeline. Two versions will disagree.
5. Work in batches that finish in minutes. Save the progress after each one.
6. Keep the load low. Pause when the system is busy.
7. Check the counts and totals of each batch.
8. Tell the users before the numbers change, and after.

## Batch record

| batch | rows read | rows written | total before | total after | status |
|---|---|---|---|---|---|

## Done when

- Every batch is recorded, and the totals are explained.
- It can stop and continue at any moment.

## Common mistakes

- One giant update that locks the table for hours.
- Changing history that was already reported, without telling anyone.
- Sending emails or events again for old rows.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
