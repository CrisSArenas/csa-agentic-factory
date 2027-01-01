# Capacity, smoothing and throttling

## The one calculation

An F-number is the number of capacity units (CU). A day has CU x 24 hours:

| Size | CU hours a day | Direct Lake: rows in one table | Files in one table |
|---|---|---|---|
| F2 | 48 | 300 million | 1,000 |
| F8 | 192 | 300 million | 1,000 |
| F32 | 768 | 300 million | 1,000 |
| F64 | 1,536 | 1,500 million | 5,000 |
| F128 | 3,072 | 3,000 million | 5,000 |

Background work is spread over the **next 24 hours**. So:

```
background share = CU hours of all background work in the last 24 hours / CU hours a day
```

Example: a job of 200 CU hours on an F64 takes 200 / 1,536 = 13% of the capacity, for 24 hours, no matter if it ran for 10 minutes or 3 hours. Moving it into the night changes **nothing** in this number.

What counts as what:

| Background, spread over 24 hours | Interactive, spread over 5 to 64 minutes |
|---|---|
| Spark jobs and notebooks, also those started by hand. Pipelines. Model refresh. Nearly everything in a warehouse or SQL endpoint | Opening and clicking reports, and queries to a model |

So report clicks hit at once, and jobs press slowly, for a whole day.

## What happens above 100%

Fabric lets you use the future first. Then it reacts in steps:

| Used from the future | What people see |
|---|---|
| Up to 10 minutes | Nothing |
| 10 to 60 minutes | Each click waits 20 seconds |
| 60 minutes to 24 hours | Reports are refused. Jobs still start |
| More than 24 hours | Everything is refused |

Jobs that already run may finish. That is why the number can still rise after the limit. Above 100% in the chart for a moment is not throttling. Look at the **throttling** chart.

The stage depends on the capacity of the one who **reads**, not of the one who stores.

## Find the cause

In the Capacity Metrics app, page Compute (it shows 14 days):

1. Choose the capacity, and the first hour that was bad.
2. Look at background and interactive separately. Background over 80% alone explains almost every case.
3. Sort the table of items by CU. Two or three items are usually most of it.
4. Go to the detail of one point in time, and find the **operation**. Refresh, query and maintenance need different repairs.
5. Look at the same weekday a week before. What is new?

## Stop it now

| Step | Effect | Price and danger |
|---|---|---|
| Stop new heavy jobs | It recovers by itself | Slow: the debt is paid by unused time |
| Make the capacity larger for some hours | Every point in time has more room, so the debt shrinks faster | Hourly price of the larger size. Moving between F256 and F512 can cancel running jobs. Set a reminder to go back |
| Pause and resume | The debt is gone at once | It is **billed** at once. All content is offline meanwhile. Needs a yes |
| Capacity overage | Pays the excess, so nothing is refused | **Three times** the normal price. It is switched on by default when a capacity is created, with a threshold for 24 hours. Check yours |

All four change something, so the owner decides. Write down the time and the stage first.

## Stop it from coming back

In this order, because the first ones cost nothing:

1. **Do less.** Refresh only what changed. Replace the import of large tables by Direct Lake. Remove unused refreshes.
2. **Protect people from jobs.** Surge protection for the capacity refuses **new** background jobs above a threshold, for example 80%, and accepts them again below a second one. It can also block a single workspace. Jobs are refused then, so somebody must see it.
3. **Separate.** What must never fail gets its own capacity. Tests and backfills get another one.
4. **Pay by use for peaks.** On-demand billing for Spark takes these jobs out of the capacity, with a limit that you set. On-demand billing for other kinds of work is in preview. Its limits are checked every five minutes, so the real use can go above them.
5. **Larger size.** If 1 to 3 are done, and normal days are above 80%.

## Choose a size

1. Take a trial or a small capacity, and run one real day.
2. Add the CU hours of the background work, and multiply by the growth you expect.
3. Divide by 0.7. That is the rule of thumb for room for people.
4. Take the next larger size.
5. Check the Direct Lake limits of this size for your largest table.
6. Check the licenses: below F64 each viewer of a Power BI report needs a paid license of their own. This can decide the size alone.

Example: 300 CU hours now, 20% growth: 360 / 0.7 = 514 CU hours a day. F32 has 768, F16 has 384. Take F32.

Spark has a second limit: one CU gives two Spark cores, with up to three times as many for a short time. If they are all in use, a notebook started by hand gets `HTTP 430 TooManyRequestsForCapacity`, and scheduled jobs wait in a queue, for at most 24 hours. This is not the same as throttling.

## Checked

Checked on 2026-12-31: [throttling](https://learn.microsoft.com/en-us/fabric/enterprise/throttling), [kinds of operations](https://learn.microsoft.com/en-us/fabric/enterprise/fabric-operations), [metrics app](https://learn.microsoft.com/en-us/fabric/enterprise/metrics-app-compute-page), [surge protection](https://learn.microsoft.com/en-us/fabric/enterprise/surge-protection), [overage](https://learn.microsoft.com/en-us/fabric/enterprise/capacity-overage-overview), [pause](https://learn.microsoft.com/en-us/fabric/enterprise/pause-resume), [resize](https://learn.microsoft.com/en-us/fabric/enterprise/scale-capacity), [on-demand billing](https://learn.microsoft.com/en-us/fabric/enterprise/on-demand-billing), [the same for Spark](https://learn.microsoft.com/en-us/fabric/data-engineering/autoscale-billing-for-spark-overview), [Spark queue](https://learn.microsoft.com/en-us/fabric/data-engineering/spark-job-concurrency-and-queueing), [licenses](https://learn.microsoft.com/en-us/fabric/enterprise/licenses), [Direct Lake limits](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-overview).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
