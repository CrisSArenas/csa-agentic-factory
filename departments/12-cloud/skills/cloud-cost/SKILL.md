---
name: cloud-cost
description: "Finds why a cloud bill is high and lowers it without breaking anything: reading the bill, waste, sizes, commitments, storage, traffic, logs, labels, budgets, and cost for each customer, on AWS, Azure and Google Cloud. Use for a bill that jumped, a savings target, savings plans or reserved instances, idle resources, missing tags, FinOps reports, or the cost of a planned change."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Cloud cost

The bill is a picture of decisions. Two thirds of savings come from things that are **not used**, and not from cheaper prices. So the order is fixed: switch off, make smaller, pay a better price. Whoever begins with contracts buys waste with a discount.

(The two thirds are our rule of thumb. Your bill may be different.)

## When to use

- The bill has jumped, or rises without more customers
- "Save 20%"
- Before signing for one or three years
- Who spends what? Labels, reports for teams
- What will the new thing cost?
- For Snowflake, Databricks and BigQuery: their own skills

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading bills, use, recommendations | Deleting, making smaller, switching off |
| `python3 scripts/cost_diff.py old.csv new.csv` | **Signing for one or three years.** It cannot be undone. Only the owner |

"Unused" is a guess until the owner has said it. First stop, then wait, then delete. Snapshots before.

## Steps

### 1. Get the right numbers

Costs after discounts, without tax and without one-time credits, by day, by service, by account. AWS: Cost Explorer or Data Exports. Azure: Cost Management exports. Google: export to BigQuery. All three can deliver the common format FOCUS.

### 2. What has changed?

```
python3 scripts/cost_diff.py april.csv march.csv
```

Show the ten largest **differences**, and not the ten largest lines. Then for each one: more use, or a higher price? And which day did it begin?

### 3. Divide by something

Cost for one customer, one order, one thousand requests. 20% more bill with 40% more orders is good news.

### 4. Switch off

| Look for | How |
|---|---|
| Disks without a machine, old snapshots, addresses without use | The list of the provider |
| Load balancers, gateways, databases without traffic | No connection for 30 days |
| Test environments at night and on weekends | 50 of 168 hours are needed: 70% less |
| Logs without an end date, old versions of files, broken uploads | Rules for the life of the storage |
| Things in strange regions | Each month |

### 5. Make smaller

Measure the busiest hour of four weeks, and month end. Processor below 40% and memory below 60% there: one size down. Newer kinds of machines and ARM are often cheaper **and** quicker.

### 6. Build it differently

The large lines: traffic through NAT, between zones and regions, out to the internet. Logs. Storage classes. Many small calls. See [failures](references/failures.md).

### 7. Only now: a better price

Commitments cover the part that **always** runs. See [decisions](references/decisions.md). Begin with one year and 60 to 70% of the lowest hour. Spot machines for everything that can be repeated.

### 8. So that it stays

- Each line has an owner. Labels are demanded when something is made
- Budget and alarm for each account, plus an alarm for strange days
- The price of a change stands in the pull request (Infracost or similar)
- Ten minutes each week with each team: the largest difference, and why

### 9. Prove it

The same numbers, a complete month later. And: answer times and errors as before. Count only what you see on the **bill**.

## Done when

- The jump is explained to at least 90%, with date and cause
- Savings are on the bill, and not in a presentation
- Nobody has lost anything, and nothing got slower
- The next jump will be seen within a day, by a person who can do something

## Common mistakes

- Signing for three years, and moving to containers in the fourth month.
- Deleting by the label "test". It was the licence server.
- Saving 40 a month with three days of work.
- Looking at the list of recommendations, and believing it. It knows the processor, and not the month end.
- Shared costs without an owner: "others" is the second largest line.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Commitments, sharing of cost, what is worth it |
| [references/failures.md](references/failures.md) | Hidden costs, line by line |
| [references/example.md](references/example.md) | 23% more, explained in an hour |
| `scripts/cost_diff.py` | Compares two months from CSV files. Nothing is sent |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
