# Before and after

"It ran through" is no proof. Proof is: each difference has an explanation.

## Three levels

| | Compare | Finds |
|---|---|---|
| Sums | Rows, amounts, keys for each day | Holes, doubles |
| Shape | Share of each kind, empty ones, middle | Wrong rule |
| Rows | 20 by chance, 10 strange ones, by hand | What the rule means |

```sql
SELECT COALESCE(a.day, b.day) AS day, a.n AS before_n, b.n AS after_n,
       a.total AS before_total, b.total AS after_total, b.total - a.total AS difference
FROM before_sums a FULL OUTER JOIN after_sums b ON a.day = b.day
WHERE a.n IS DISTINCT FROM b.n OR a.total IS DISTINCT FROM b.total
ORDER BY ABS(COALESCE(b.total, 0) - COALESCE(a.total, 0)) DESC;
```

## Say it **before**

Write down what you expect, before it runs: "Sum for all days equal, since rows only move between days. First day loses, last day wins." Then compare. If you look first and explain afterwards, each number looks plausible.

| Kind of change | Expected |
|---|---|
| Hole is filled | Only days in the hole change. All others: zero difference |
| Rule changes | Only rows that the rule touches. Count them before |
| Doubles away | Rows less, keys equal |
| Time zone | Sum over everything equal, moved between neighbors |
| New column | All other columns exactly equal |

"All others zero" is the strongest check. Changes where nothing should change: stop at once.

## Against somebody else

The source, accounting, the bank, last year's report. Your own before and after can both be wrong.

## Numbers that were reported

If a closed month changes: who signed it? They decide if it is changed, or if the correction is booked **today**. In bookkeeping, mostly the second. Keep "as reported" and "as we know now" side by side, with both dates.

## What one tells people

```
On 12 May we recalculate the sales by hour from 3 Feb to 11 May.
Changes:   which hour a sale belongs to. In 4 stores.
Stays:     sums by week and month.
You see it: in "Sales by hour". Peaks move by one hour.
From when: 13 May, 8:00.  Questions: ...
Old numbers: until 31 August in "sales_by_hour_old".
```

Short, in their words, with what does **not** change. That is what they want to know first.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
