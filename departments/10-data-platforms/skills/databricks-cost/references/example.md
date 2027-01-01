# Example: the bill grew by half

*The company, prices and numbers are made up. The method and the arithmetic are real.*

## The question

> "Databricks went from 18,000 to 27,000 dollars a month. Please make the clusters smaller."

The second sentence is already an answer. We put it aside, and start with the first.

## 1. What grew

Script 1, list prices:

| Product | Before | Now | Change |
|---|---|---|---|
| All-purpose compute | 6,200 | 10,900 | +4,700 |
| Jobs | 5,800 | 6,300 | +500 |
| SQL warehouses | 4,100 | 4,600 | +500 |
| Predictive optimization | 300 | 2,900 | +2,600 |
| Other | 1,600 | 2,300 | +700 |
| **Sum** | **18,000** | **27,000** | **+9,000** |

Two lines make 7,300 of the 9,000. Jobs and warehouses are large, but they hardly grew.

## 2. All-purpose compute: 4,700

Script 2 shows two clusters.

**`team_shared`**, 5.50 an hour. Since the 4th, auto termination is `0`. Someone needed it for one long test, and did not set it back.

```
Before:  220 hours a month x 5.50 = 1,210
Now:     720 hours a month x 5.50 = 3,960
Growth:                             2,750
```

**`etl_temp`**, 10.00 an hour. It is new, and it runs a notebook on a schedule, 6.5 hours each night.

```
6.5 hours x 30 nights x 10.00 = 1,950
```

Together 4,700. The line is explained completely. And a *smaller* cluster would have been the wrong repair in both cases: one should be off, and the other should not exist.

## 3. Predictive optimization: 2,600

The first idea in the team: "Switch it off. We did not ask for it."

| Idea | If true, I would see | Found |
|---|---|---|
| It works on everything without use | Many tables with a little cost each | No. 94% is **one** table, `web.events`. **Idea given up** |
| One table gives it too much work | One table, always the same operation | Yes: `CLUSTERING`, again and again |

The history of `web.events` shows a `CREATE OR REPLACE TABLE` every hour, with all 2 years of data. Each time, all files are new, and must be sorted again. The job only needed the last day.

## 4. The plan

| # | Change | Saves a month | Who notices | Way back | Your answer |
|---|---|---|---|---|---|
| 1 | `team_shared`: auto termination 30 minutes | 2,750 | The first person in the morning waits a few minutes | Set it to the old value | |
| 2 | `etl_temp`: becomes a job on serverless, standard mode | 1,320 | Nobody. It is ready at 03:40 instead of 03:10 | The old notebook stays for 14 days | |
| 3 | `web.events`: replace only the last day | 2,480 | Nobody | The old job is in git | |
| 4 | Compute policy: at most 60 minutes auto termination, tag `team` required | Protection | People who create clusters | Remove the policy | |
| 5 | Budget of 22,000 with mails at 75% and 100% | Protection. It stops nothing | The platform team | Delete it | |

How number 2 was calculated: three test runs in the development workspace cost 21.00 each.

```
Now:      65.00 a night x 30 = 1,950
Later:    21.00 a night x 30 =   630
Saving:                        1,320
```

**Expected:** 2,750 + 1,320 + 2,480 = 6,550.

**Not included:** the machines of the two classic clusters on the cloud bill. They fall as well, so the real saving is larger.

## 5. Four weeks later

| Product | Before the change | After | Why |
|---|---|---|---|
| All-purpose compute | 10,900 | 6,260 | Changes 1 and 2 |
| Jobs | 6,300 | 6,950 | The work of `etl_temp` is here now |
| SQL warehouses | 4,600 | 4,620 | Not changed |
| Predictive optimization | 2,900 | 430 | Change 3 |
| Other | 2,300 | 2,290 | Not changed |
| **Sum** | **27,000** | **20,550** | **6,450 less** |

We expected 6,550. The same number of rows was loaded, and 3% more queries were asked. Jobs went **up**, and that is correct: a report that shows only the falling line would be dishonest.

## The report

> **Cause of the growth:** a cluster that never stopped, a schedule on the wrong kind of compute, and a table that was rewritten each hour.
> **Result:** 6,450 dollars a month less, at list price, after four weeks.
> **Protection:** a policy and a budget. The test mail arrived after 9 hours, so it is a warning and not a brake.
> **Not looked at:** "Other" (+700) and the cloud bill.
> **For you to decide:** 23% of the cost has no team. Should we force the tag for serverless too?

## What to notice

- "Make the clusters smaller" would have saved a little, and hidden both mistakes.
- The unpopular line was not the cause. It showed where the cause was.
- The line was explained to the last dollar before anything was changed. A rest that nobody can explain is the next surprise.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
