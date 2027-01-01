# Example: one wave, from Redshift to Snowflake

*Made up. The arithmetic is real.*

## 1. Why

"The cluster is full in October, and the contract ends in December. Goal: off on 31 December, and running cost below 40,000 a month." So every question has a measure.

## 2. The inventory for the area "Sales"

From one year of query logs:

| | Number | Share |
|---|---|---|
| Tables | 412 | 100% |
| Read in the last 12 months | 143 | 35% |
| Read only by jobs that fill other unread tables | 58 | |
| **Really needed** | **85** | **21%** |

412 - 85 = 327 tables are not moved. Their owners got a list and two weeks. 9 were claimed back. So 94 tables move.

Of 61 reports, 22 were opened in the last half year. And one, for the auditors, is opened only in March. It was found because the log covered a whole year.

## 3. The pieces

| Way | Tables | Reports |
|---|---|---|
| Move as it is | 61 | |
| Translate | 30 | 21 |
| Build new | 3 | 2 |

"Build new" are three tables of a procedure with 2,400 lines, which nobody understands anymore.

## 4. Running both

Both sides are loaded from the same files. Each night, both make a summary: for 94 tables and the last 35 days, with rows, sums and different keys.

First night:

```
$ python scripts/compare_results.py old.csv new.csv --tolerance avg_price=0.1%
```

| Result | Numbers |
|---|---|
| Same or close | 9,212 |
| Different | 658 |

658 differences are not 658 mistakes. Sorted by table and metric, they are **three** groups:

| Group | Differences | Cause | Repair |
|---|---|---|---|
| Rows of each day, in 9 tables | 9 x 35 x 2 = 630 | Time zone. Redshift had UTC, and the new load used the session's zone | One setting for the load |
| `sum_tax` in one table | 27 | The old side rounds each row, and the new one the sum | The owner decides |
| One day in `returns` | 1 | A part was loaded twice | Load again, and replace the day |

Check: 630 + 27 + 1 = 658.

## 5. Who is right about the tax?

Largest difference in one day: 0.14. We follow one invoice: the law in this country demands rounding for each **invoice**. Both sides were wrong. The old one for years.

Finance decides: the new side rounds for each invoice from January on. Until then, it does the same as the old one, so that the comparison stays clean. That is written down, with a name.

## 6. 34 nights

| Nights | Open differences |
|---|---|
| 1 | 658 |
| 2 to 6 | 28, 28, 27, 27, 0 |
| 7 to 34 | 0, except for night 19 |

Night 19: a source file came late, and only one side had waited for it. The new job now checks if all files are there. This was no mistake in the numbers, but the best find of the whole parallel run.

Nights 7 to 34 include one month-end. Finance signed on day 35.

## 7. The switch, Tuesday 7:00

Reports read through views in one schema, so only the target of these views changes. The way back was tried the Thursday before: 4 minutes.

At 7:20, a planner calls: "My spreadsheet is empty." It had read a table **directly**, past the views. It was not on any list. It takes 15 minutes to connect it.

## 8. Switching off

| Day | Step |
|---|---|
| 0 | Switch. The old side is still loaded |
| 30 | Old side is read-only. Two more spreadsheets appear |
| 60 | Archive as Parquet, one table is restored as a test |
| 61 | Tables of "Sales" are deleted on the old side |

## 9. Was it worth it?

| | Plan | Real |
|---|---|---|
| Running cost of this area | 9,000 | 8,300 a month |
| Time | 12 weeks | 14 weeks |
| Time for translating SQL | 40% | 15% |
| Time for comparing and talking to owners | 20% | 45% |

The last two lines changed the plan for the next wave.

## What to notice

- 77% of the tables never moved. That was the fastest work of all.
- 658 differences had three causes. Group them before you begin to repair.
- The comparison found a mistake in the **old** system.
- Nobody knows all spreadsheets. Plan for the call at 7:20.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
