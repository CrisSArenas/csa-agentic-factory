# Example: Monday, 8:10, no report opens

*The company and the numbers are made up. The method and the arithmetic are real.*

## 1. The problem in one line

> Since about 7:40, all reports show "Your organization's Fabric compute capacity has exceeded its limits". On Friday everything was fine.

"All reports" and this text point to the capacity, and not to a model. So we do not open a single report. We open the Capacity Metrics app.

The capacity is an F32: 32 x 24 = **768 CU hours a day**.

| Background work in the last 24 hours | CU hours |
|---|---|
| Nightly notebooks | 310 |
| Refresh of 9 import models | 180 |
| Loads in the warehouse | 140 |
| Notebook `backfill_2019_2024`, Sunday 22:00 | 260 |
| **Sum** | **890** = 116% |

Without the backfill it is 630, or 82%. So Sunday's notebook was the last drop, but the glass was almost full every day.

## 2. Limit the damage

| Option | What it means here |
|---|---|
| Wait | The backfill counts until Sunday's 24 hours are over, this evening. Too late |
| Pause and resume | Works at once, but takes the warehouse offline during the morning load, and bills the debt |
| F64 for one day | 890 / 1,536 = 58%. The debt shrinks fast. Costs the double hourly price for one day |

The owner says yes to F64, at 8:25. At 8:50 the reports open. We set a reminder for Tuesday, 9:00, to go back to F32.

**What we did not do:** leave it at F64 "to be safe". It would have hidden the cause for a year.

## 3. Why is the glass full?

180 CU hours go to import models, which copy whole tables every night. The largest is `sales`: 210 million rows. It is a good case for Direct Lake. Before we promise it, we check the limits of an F32:

| | Limit | `sales` | |
|---|---|---|---|
| Rows | 300 million | 210 million | Fits |
| Files | 1,000 | **4,300** of about 3 MB | Does not fit |

With these files, the refresh of a model on OneLake would fail. The reason is a load every 15 minutes, and no care for the table since March.

**In development:** `OPTIMIZE` with V-Order, and automatic compaction switched on. Now there are 60 files. The new model for `sales` and the other large tables needs 35 CU hours a day instead of 180.

## 4. The test that failed

The numbers are the same from Spark, SQL and the report: 1,284,310.55 for last Friday. Then we sign in as a test user of the region North.

He sees **all four regions.**

The rule for regions was in the SQL endpoint, and in the old import model as a copy. The new model reads the files in OneLake with a fixed identity, so the SQL rule does not count. We write the rule as a role in the new model, and test again: North sees only North, and a user without a region sees nothing. This test is now part of every deployment.

## 5. So that it does not come back

| Change | Effect | Who decided |
|---|---|---|
| Direct Lake for the large models | 145 CU hours a day less | BI lead |
| Backfills run with on-demand billing for Spark, with a limit | They no longer touch the capacity | Platform owner |
| Surge protection: refuse new jobs at 80%, accept again at 70% | People keep their reports, jobs may be refused | Platform owner |
| Message to the on-call person when jobs are refused | Nobody finds it by accident | Data team |
| Weekly look at files for each table | No second 4,300 | Data team |

New normal day: 310 + 140 + 35 + 10 for table care = 495 CU hours, or **64%** of an F32.

## The report

> **Cause:** a backfill of 260 CU hours on Sunday, on a capacity that was 82% full every day.
> **Proof:** 890 of 768 CU hours in the metrics app. Stage "all rejected" from 7:40.
> **Effect:** no reports from 7:40 to 8:50.
> **Repair:** F64 for one day. Large models moved to Direct Lake. Backfills are separate.
> **Found on the way:** the row rule did not work in the new model. Repaired before release.
> **Not checked:** the six small import models, and whether F16 would be enough in summer.

## What to notice

- The message named the capacity, so nobody lost an hour inside a report.
- The larger size was a bandage with an end date, and not the cure.
- The limits for Direct Lake were read before the promise, and not after it.
- All numbers were right, and the release was still wrong. Only the test user showed it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
