# Playbook: cut the bill

**Result:** the monthly bill is lower, nobody is waiting longer, and it does not grow back in silence.

## Say this to begin

```
Use the cut-costs playbook for WHICH BILL. It was HOW MUCH, and is now HOW MUCH.
Nobody may wait longer because of it. Do not delete or sign anything without my yes.
Show me the five largest differences first, and the day on which each began.
```

## The steps

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | The bill of three months, by service and owner | `cloud-cost` | The five largest items are 80 percent, or you know why not |
| 2 | What is the value for users? | owner | Cost for each customer or order |
| 3 | Switch off what nobody uses | `cloud-cost` | **Ask** before each deletion, backup first |
| 4 | Right size | `capacity-planning` | Based on measured load |
| 5 | The largest item in depth | see below | One change, measured |
| 6 | Long contracts last | `cloud-cost` | Only for what is stable, decided by the owner |
| 7 | Limits and alarms | `quality-bar`, `observability` | A made alarm has arrived |
| 8 | After a month | `skeptic` | Saving was seen on the real bill |

| Largest item | Open |
|---|---|
| Snowflake, Databricks, BigQuery | `snowflake-cost`, `databricks-cost`, `bigquery-cost` |
| Calls to AI models | `ai-cost`, `ai-gateway` |
| Own graphics cards | `gpu-planning`, `model-serving` |
| Databases | `postgres-tuning`, `sql-tuning` |
| Logs and numbers | `monitoring-stack` |

**Do not save on** backups, security logs and the second copy of what earns the money, without a written yes of the owner.

## Order matters

1. **Off:** what nobody uses. Often the largest part, and nobody notices it
2. **Less often:** the report that runs every five minutes and is read on Mondays
3. **Smaller:** sizes that someone chose "to be safe"
4. **Different:** storage classes, traffic between zones, caches
5. **Cheaper:** contracts for one or three years, only for what is left

Whoever starts with number 5 buys the waste at a discount, for three years.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| Saved 30 percent, and the bill is the same | Only the calculation was lower | Count what is on the invoice |
| Something was deleted that one team needed | It was "unused" for 30 days | Stop, wait, then delete. Snapshot before |
| Cheaper, and now it is slow | Size was cut by the average | Look at the busiest hour and at month end |
| It grew back in three months | No owner, no limit | A name for each large item, and an alarm for each day |
| Two days of work for 40 a month | Started at the easy end | Sort by money for an hour of work |

## The plan you should get

| Change | Saves a month | Who may notice | Way back | Your answer |
|---|---|---|---|---|
| Test systems off at night | 2,900 | Whoever works late | One button | yes / no |
| Report every hour instead of every five minutes | 1,100 | Nobody, asked | One setting | yes / no |

*The numbers are made up.* The form is in `cloud-cost`, file `SAVINGS.md`.

## What you have at the end

A smaller invoice that you have seen, a list of changes with names, answer times as before, and an alarm that rings on the first strange day, and not at the end of the month.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
