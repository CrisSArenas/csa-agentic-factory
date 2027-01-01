---
name: databricks-cost
description: "Finds where Databricks money goes, cuts waste without slowing people down, and keeps it visible with tags, policies and budgets. Use when a Databricks bill is high or grew suddenly, when someone asks about DBUs, idle clusters, auto termination, serverless or classic compute, SQL warehouse size, system.billing.usage, cost per job or per team, or wants a budget or a limit."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Databricks cost

The largest savings are usually boring: a cluster that nobody switched off, a scheduled job on a cluster made for people, a table that is rewritten every hour. Look for these before you tune any query.

## When to use

- The bill is high, or it grew and nobody knows why
- Before a new team, a new product or an AI feature starts
- Someone asks what one job, team or dashboard costs
- Not for one slow query that is not expensive. Start with `sql-tuning` or `spark-tuning`
- Not for the bill of the whole cloud account. Start with `cloud-cost`

## What you need

- Read access to `system.billing`, `system.compute`, `system.lakeflow`, `system.query` and `system.storage`. An account admin can give it. Do not ask to **be** an account admin.
- The discount in your contract. Without it, all numbers are list prices. Say so in each report.
- The cloud bill, if classic compute is used. Classic machines are paid **twice**: DBUs to Databricks, and the machines to the cloud provider. The system tables show only the first part.

Everything in `scripts/` only reads. The queries use a little compute, so take a small warehouse.

## Steps

### 1. See what grew

Run `scripts/1_where_cost_goes.sql`. It compares 30 days with the 30 days before, by product.

- Look at the two or three largest **changes**, and the two or three largest lines. They are often not the same.
- Did one day jump? Find that day first. Something started on it.
- A line that nobody in the room can explain is the best place to begin.

### 2. Find compute that waits

Run `scripts/2_idle_clusters.sql` and `scripts/3_idle_warehouses.sql`.

| You see | Do |
|---|---|
| A cluster for people with auto termination `0` or many hours | Set it. This is the fastest saving there is |
| A scheduled job on all-purpose compute | Move it to a job, serverless or job compute |
| A warehouse that is billed in hours without any query | Shorter auto stop, or find the small query that wakes it |

### 3. Find the expensive work

Run `scripts/4_expensive_jobs.sql`. For each of the top ten, ask in this order:

1. **Does anyone need it?** Ask the reader, not the builder.
2. **Does it need to run this often?** Each hour for a report that is read on Monday?
3. **Does it do the same work again?** Loading everything instead of what changed.
4. **Is it in the right mode?** Serverless jobs start in performance mode by default. Standard mode uses fewer DBUs, if a start of 4 to 6 minutes is fine.
5. **Only then:** can the code be faster?

### 4. Look at the quiet lines

Run `scripts/5_table_care.sql`. Automatic care of tables costs money too. It is normally well spent. If one table takes most of it, the **table** is written in a bad way. Repair that, and do not switch the care off.

### 5. Give every cost a name

Run `scripts/6_without_a_name.sql`. It shows which part of the cost has no tag. Under 10% without a name is a good goal (a rule of thumb).

- Classic compute: tags, forced by a compute policy.
- Serverless: **usage policies**. Tags on clusters do not reach serverless work.
- A pipeline does not take over the policy of the job that starts it. Set it on both.

### 6. Write the plan and get a yes

For each change: what, saving for a month, who will notice, the way back, who decides. Sort by saving against risk. See the [example](references/example.md).

**These need the owner's approval:** each change of a cluster, warehouse, schedule, policy or budget, and stopping anything that runs. Stopping a cluster ends the work of everybody on it.

### 7. Make it stay

- A compute policy with a maximum for auto termination, for DBUs per hour, and with a required tag.
- A budget for the account and for each team. **A normal budget sends messages and stops nothing**, and the message can come up to 24 hours late.
- A timeout on each job.
- One look at step 1 each week, by a named person.

### 8. Prove the saving

Compare the same weekdays, with the same amount of work, after at least two weeks. Add up corrections: rows with a negative amount belong to the sum. Look at the cloud bill as well when work moved between classic and serverless.

## Done when

- The largest lines and the largest changes each have a reason and an owner
- Every change has a measured result, or was undone
- Policy and budget exist, and a test message reached a person
- The report says: list price or real price, with or without the cloud bill

## Common mistakes

- Filtering out the negative rows in `system.billing.usage`. They correct older rows. Without them the sum is too high.
- Judging today or yesterday. Rows arrive late.
- Switching off predictive optimization to save money, and paying more for slow reads later.
- Making a cluster smaller that does nothing. It should be **off**.
- Calling something a saving because the DBUs went down, while the cloud bill went up.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You choose compute, times, sizes, tags or limits |
| [references/failures.md](references/failures.md) | You see a sign and want the cause and the repair |
| [references/example.md](references/example.md) | You want to see a finished plan |
| `scripts/*.sql` | You need the numbers. They need a Databricks account |

Databricks publishes its own agent skills and MCP servers. Use them for live access when they are installed.

Not connected to or approved by Databricks.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
