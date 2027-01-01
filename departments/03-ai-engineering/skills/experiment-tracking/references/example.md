# Example: 23 runs for a search

*Made up. The arithmetic is real.*

## 1. Before

Search in spare parts, 90 questions with the right part. "Around 70%, I think, or that was with the other data." Four people tried for a month. 31 files: `test_final_new.ipynb` ...

## 2. Order

```
Question of the series: reach recall@5 of 85%, below 300 ms, until 30 May, at most 25 runs and 80 in money.
Fixed: parts list of 2 May (sha 9c1e...), 90 cases v3, hidden 60 more.
```

Baseline, run today: **61%** = 55 of 90. Not 70.

Spread over three repeats: 0. Search is always the same. But with 90 cases: one point up or down means little, plus or minus 10 as a range. So: count case by case.

## 3. Read mistakes

35 mistakes:

| Group | |
|---|---|
| A Number typed differently ("4711-A", "4711 A", "4711a") | 14 |
| B Customer's word ("rubber ring" = "seal") | 11 |
| C Right model series missing | 6 |
| D Case wrong | 4 |

D: corrected, **v4**. Baseline calculated anew: 59 of 90 = 66%.

The team had wanted to try a larger embedding model. It would help B at most: 11 of 90.

## 4. Runs

| # | Changed | Of 90 | Better / worse | Kept | Learned |
|---|---|---|---|---|---|
| 1 | Baseline v4 | 59 | | | |
| 2 | Numbers brought into one form | 71 | 13 / 1 | Yes | The one: "M8" became "M 8" |
| 3 | The one repaired | 72 | 1 / 0 | Yes | |
| 4 | Larger embedding model | 73 | 4 / 3 | **No** | Twice as slow for nothing |
| 5 | List of words, 40 pairs from service | 78 | 7 / 1 | Yes | |
| 6 | Re-ranking | 76 | 3 / 5 | No | Does not know part numbers |
| 7 | Re-ranking only without a number in the question | 80 | 2 / 0 | Yes | |
| 8 to 14 | Weights of both searches, 7 values by chance | 78 to 81 | | No | Flat. Does not matter |
| 15 | Ask back if the series is missing | 84 | 4 / 0 | Yes | Group C |
| 16 to 22 | Each part taken away once, plus two repeats | | | | Word list carries 6, numbers 12, re-ranking **1** |

84 of 90 = 93%. Limit 85%.

## 5. Take away

Re-ranking brings 1 and costs 140 ms. Out. 83 of 90.

## 6. Run 23: hidden pile, once

52 of 60 = **86.7%**. Not 92%. This number is in the report.

Why less? Word list was made while looking at the 90. Normal.

## 7. Price

23 runs, 31.00, six days. The month before: no usable result, and among the 31 files were three that had already done the thing with the numbers. Nobody had written it down.

## 8. Handed over

One page. Under "did not work": larger model, re-ranking for numbers, weights. In August, a new colleague asked: "Have you ever tried a larger embedding model?" Line 4.

## What to notice

- The baseline was 61 and not "around 70". Everything before was compared with a wrong number.
- Reading 35 mistakes decided on the order. The favorite idea brought 1.
- 93% on the work pile, 87% in truth. Said, and not hidden.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
