# Example: the bill grew by 40%

*The company and the numbers are made up. The method and the arithmetic are real.*

## The question

> "Snowflake went from 5,000 to 7,000 credits a month. Nothing changed. Please reduce it."

## 1. Where it goes

| Service | Before | Now |
|---|---|---|
| Warehouses | 4,700 | 5,450 |
| Automatic clustering | 100 | 1,300 |
| Other | 200 | 250 |

Two different stories. The warehouses grew by 750. Clustering grew by 1,200, and nobody had mentioned it.

**What we did not do:** start to tune queries. The largest growth is not in the queries.

## 2. Clustering

The history shows one table, `events`, since the 9th. On that day someone added a clustering key on `event_id`. Almost every value is different, so the table is sorted again and again.

**Does it help anyone?** Script 5 for queries on `events`: they filter on `event_date`, and never on `event_id`. So the key costs 1,200 credits a month and helps nobody.

**Proposal:** suspend the clustering today. It deletes nothing, and can be switched on again with one command.

## 3. Idle time

| Warehouse | Size | Used | Idle |
|---|---|---|---|
| `bi_wh` | Medium | 774 | 91% |
| `load_wh` | X-Large | 960 | 11% |

`bi_wh` suspends after 600 seconds. A dashboard refreshes every 15 minutes, from 7:00 to 19:00. The query needs about one minute.

```
Now:          1 min work + 10 min waiting = 11 min, 48 times a day = 8.8 h x 4 credits = 35.2 a day
With 60 s:    1 min work +  1 min waiting =  2 min, 48 times a day = 1.6 h x 4 credits =  6.4 a day
Saving:       28.8 a day, about 634 in a month with 22 working days
```

Ask also: does anybody look at this dashboard every 15 minutes? The owner says "once in the morning". An hourly refresh saves even more, but one change at a time.

## 4. Size

`load_wh` is X-Large and runs several jobs. The nightly one takes 40 minutes, does not spill and does not wait. We test Large with a copy of the job:

| Size | Time | Credits for one run | Spilled |
|---|---|---|---|
| X-Large | 40 min | 10.7 | 0 |
| Large | 55 min | 7.3 | 0 |
| Medium | 2 h 50 min | 11.3 | 190 GB remote |

Large is the best. Medium is smaller **and** more expensive, because it spills.

## 5. The plan for the owner

| # | Change | Saves per month | Risk | Way back | Your answer |
|---|---|---|---|---|---|
| 1 | Suspend clustering on `events` | 1,200 | None found | `alter table events resume recluster` | |
| 2 | `bi_wh`: suspend after 60 s | about 634 | The first click after a pause may take a little longer | Set it to 600 | |
| 3 | `load_wh`: Large | about 100 | The job ends 15 minutes later, still 3 hours before work begins | Set it to X-Large | |
| 4 | Timeout of 30 minutes on `bi_wh` | Protection | A very long report would be cancelled. The longest one in 90 days took 6 minutes | Remove it | |
| 5 | Monitor for both warehouses, budget for the account | Protection | Messages only, in the first month | Remove it | |

**Expected:** about 1,930 credits less, which is almost the whole growth.

**Not looked at:** storage (3% of the bill) and the AI services (not used).

## 6. Four weeks later

| | Before | After | Same work? |
|---|---|---|---|
| Clustering | 1,300 | 100 | Yes |
| `bi_wh` | 774 | 148 | Yes, 2% more queries |
| `load_wh` | 960 | 861 | Yes |

No complaints about speed. A rule was added: a new clustering key needs a query that proves the benefit.

## What to notice

- The loudest idea was "tune the queries". The numbers said something else.
- Each change stands alone, so each one can be undone alone.
- Two of the five changes save nothing today. They stop the next surprise.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
