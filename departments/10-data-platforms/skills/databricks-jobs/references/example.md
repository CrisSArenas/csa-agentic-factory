# Example: Monday's revenue is twice as high

*The company and the numbers are made up. The arithmetic is real.*

## The message

> "Revenue for Sunday shows 192,620.80. The shop system says 96,310.40. The job was green."

The first number is exactly two times the second. That is the best hint in the whole case.

## 1. What was written?

Before we open any code, we look at the target:

```
DESCRIBE HISTORY sales_prod.silver.order_lines LIMIT 5

version  time (UTC)  operation  rows      job           run
  812    03:31       WRITE      812,400   orders_daily  run 55
  811    03:22       WRITE      812,400   orders_daily  run 55
  810    (Sunday)    WRITE      798,050   orders_daily  run 54
```

Two writes, the same number of rows, the same run.

## 2. Two ideas, and what they would look like

| Idea | If true, I would see | Found |
|---|---|---|
| The source sent the file twice | Two files, or one file with 1,624,800 lines | One file with 812,400 lines. **Idea given up** |
| The task ran twice | Two tries of one task | Yes. Try 1 failed at 03:23, try 2 was good at 03:32 |

The team had already written to the shop to complain about double files. The line count took one minute and would have saved that mail.

## 3. Why did it run twice?

`load_orders` does two things: it appends the rows, and then it asks an API for the expected number. At 03:23 the API did not answer. The task failed **after** the append. The retry did exactly what it should: it started the task again from the beginning.

Nobody had set retries. The job runs on serverless, and there the platform can retry by itself.

## 4. What we saw on the way

The job has four tasks: `load_orders`, `build_revenue`, `publish`, and `cleanup`, which always runs at the end. We looked at the last 30 runs:

| State of the run | Runs |
|---|---|
| Succeeded | 27 |
| Succeeded with failures | 3 |
| Failed | 0 |

In those three runs `publish` had failed. But `cleanup` was the only last task, and it was good. So the run counted as a success, and no alert was sent. The dashboard had shown old numbers on three days, and nobody knew.

This was not our task. But it is the same job and the next incident, so it goes into the report.

## 5. The repair

**Now, after a yes from the owner:** write Sunday again.

```sql
INSERT INTO TABLE sales_prod.silver.order_lines
REPLACE WHERE order_day = '2026-03-08'
SELECT * FROM sales_prod.bronze.order_lines_raw WHERE order_day = '2026-03-08';
```

| Sunday | Before | After |
|---|---|---|
| Rows | 1,624,800 | 812,400 |
| Revenue | 192,620.80 | 96,310.40 |

**For good, through git:**

1. `load_orders` replaces its day, and no longer appends. It stops if the source has 0 rows, because an empty source would delete the day.
2. The question to the API is now its own task. When it fails, nothing is written again.
3. A last task runs when at least one task failed, and stops with an error. So the run is red.
4. A timeout of 90 minutes. There was none.

## 6. The proof, in the test target

| Test | Result |
|---|---|
| The same day, run twice | 812,400 rows both times, the same sum |
| Stopped after the write, then repaired | 812,400 rows |
| Source with 0 rows | The task stops, the old rows are still there |
| `publish` broken on purpose | The run is red. The alert reached the phone of the person on call after 2 minutes |

## The report

> **Cause:** the load appended its rows and failed after that. The automatic retry appended them again.
> **Effect:** Sunday was doubled in one table and two reports, from 03:31 to 10:05 on Monday.
> **Repaired:** the day was written again. The job can now be repeated safely, and was tested.
> **Also found:** three failures of `publish` in 30 days without an alert. Repaired in the same change, with your approval.
> **Not checked:** the 11 other jobs of this team. `scripts/2_risky_jobs.sql` lists 7 of them without a timeout.

## What to notice

- "Exactly twice" pointed to a repeat. A factor of 1.3 would point somewhere else.
- The retry was not the mistake. The append was.
- A green run was accepted by everyone for weeks, because nobody had asked what green means.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
