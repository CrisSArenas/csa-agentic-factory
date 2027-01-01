# Example: from 5,400 to 10,300 dollars

*The company and the numbers are made up. The method and the arithmetic are real. Prices are the list prices in [decisions](decisions.md), and the free first TiB is left out.*

## The question

> "BigQuery went from $5,400 to $10,300 in one month. Finance says we should buy slots."

## 1. Split the bill

| Box | Before | Now | Change |
|---|---|---|---|
| Analysis, on-demand | 4,000 | 8,750 | +4,750 |
| Storage | 1,150 | 1,300 | +150 |
| Streaming | 250 | 250 | 0 |
| **Sum** | **5,400** | **10,300** | **+4,900** |

One box explains almost everything. On-demand went from 640 to 1,400 TiB. The line jumps on the 1st of the month.

## 2. Who and what

Script 2, for 30 days:

| Query | Runs | TiB | Who |
|---|---|---|---|
| Live sales tile | 8,640 | 691 | Dashboard account |
| Nightly build | 30 | 210 | Pipeline account |
| `select *` in notebooks | 410 | 140 | 6 people |
| All others | | 359 | |
| **Sum** | | **1,400** | |

8,640 runs are one every five minutes, day and night. The tile was released on the 1st. Each run reads 0.08 TiB, because it filters on `updated_at`, and the table is partitioned by `order_date`. So it reads 548 days to show two.

**Repair:** a second filter, `order_date >= date_sub(current_date(), interval 1 day)`. Now it reads 2 of 548 days: 0.08 x 2 / 548 = 0.0003 TiB. For 8,640 runs, that is 2.5 TiB instead of 691.

**Saving:** 688.5 TiB x $6.25 = **$4,303 a month.** The owner of the tile confirms that orders are never changed after the next day.

## 3. And the slots?

Now, and not before, we look at the offer. After the repair, 711.5 TiB are left: $4,447. Script 4 gives for this work:

```
used slot hours        38,000
estimated to be billed 61,000        (the autoscaler, with a maximum of 400)
slot hours for each TiB 61,000 / 711.5 = 86       break-even 104
```

| | A month |
|---|---|
| On-demand, after the repair | $4,447 |
| Enterprise: 61,000 x $0.06 | $3,660 |
| Standard: 61,000 x $0.04 | $2,440 |

Standard looks best. But two tables have row policies, and Standard does not support them. So it is out.

Enterprise could save about $787, or 18%. It is an estimate, and queries may wait. **Proposal:** try it for two weeks with the nightly build only, without a commitment.

If we had bought slots in the first meeting, the broken tile would have filled them day and night, and a commitment would have kept it that way for a year.

## 4. Storage

Script 5 shows two datasets worth a look:

| Dataset | Logical | Physical | Choose |
|---|---|---|---|
| `raw`: 6,000 GiB active, 20,000 long-term. On disk 1,700 and 4,000 | 138 + 320 = $458 | 68 + 80 = $148 | Physical: saves **$310** |
| `staging`: 2,000 GiB active, rebuilt each night. On disk 500, plus 7,000 of old versions | $46 | 7,500 x 0.04 = $300 | Stay logical |

The same switch saves $310 in one dataset, and would cost $254 more in the other.

## 5. Limits

We wanted 5 TiB a day for each user. Then we looked at the pipeline account: 210 TiB in 30 days is 7 TiB a day. The quota has one number for everybody, so it would have stopped the nightly build on the first night. The pipeline moves to its own project first.

## 6. The plan for the owner

| # | Change | Saves a month | Who may notice | Way back | Your answer |
|---|---|---|---|---|---|
| 1 | Date filter in the sales tile | $4,303 | Nobody | Old query | |
| 2 | `raw` to physical storage | $310 | Nobody | Back after 14 days | |
| 3 | Pipeline into its own project | Protection | The data team, one day | Old project stays two weeks | |
| 4 | Quota: 5 TiB for each user, 50 TiB for the project | Protection | Heavy users see a message | Raise it | |
| 5 | Two weeks of slots for the nightly build | About $0 in the test | The build may end later | Remove the assignment | |

**Not looked at:** the project of the marketing team, where we have no rights. 23 queries on protected tables hide their bytes.

## 7. Four weeks later

| | Before | After | Same work? |
|---|---|---|---|
| On-demand | $8,750 | $4,410 | Yes, 1% more queries |
| Storage | $1,300 | $985 | Yes |
| Streaming | $250 | $250 | Yes |
| **Sum** | **$10,300** | **$5,645** | |

The slot test ended with no: the nightly build needed 90 minutes instead of 40 with 400 slots, and the saving was $60.

## What to notice

- The offer on the table was the last thing we checked, and not the first.
- The cheapest edition was not possible, for a reason that is not about price.
- A good limit would have broken the night. It was found with one division.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
