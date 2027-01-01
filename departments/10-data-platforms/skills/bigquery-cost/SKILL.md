---
name: bigquery-cost
description: "Finds what drives a BigQuery bill, cuts it without surprising anyone, compares on-demand with editions and slots, picks logical or physical storage billing, and sets quotas and limits. Use when BigQuery costs too much or jumped, when someone asks who spent it, wants slots, reservations, a commitment, a limit for each user, or sees 'Query exceeded limit for bytes billed' or 'Custom quota exceeded'."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# BigQuery cost

There are two ways to pay for queries, and they punish different things. On-demand charges for the bytes a query **could not skip**, no matter how hard it worked. Editions charge for the slots that were **switched on**, no matter how little was read. Know which one a project uses before you advise anything.

Not connected to or approved by Google.

## When to use

- The bill is high, or it grew and nobody knows why
- "Should we buy slots?", or a commitment is about to renew
- Before a new team, dashboard tool or program gets access
- Storage grows faster than the data
- Not for the layout of a new table. Use `bigquery-design`
- Not for one slow query that is cheap. Use `sql-tuning`

## What you need

- The billing report or export. It is the truth. The job views are only the explanation.
- `roles/bigquery.resourceViewer` and `roles/bigquery.metadataViewer` for the scripts, on the organization if possible
- The prices of **your** region and contract

The files in `scripts/` only read. Replace `region-eu` first. They read metadata, which costs a little too, so keep the date filters.

## Steps

### 1. Split the bill by SKU

Group the billing report by SKU for this month and the one before. Put each line in one of five boxes:

| Box | Go to |
|---|---|
| Analysis, on-demand (TiB) | Step 2 and 3 |
| Editions (slot hours), commitments | Step 4 |
| Storage, active and long-term, logical and physical | Step 5 |
| Streaming writes and reads | [failures](references/failures.md), part D |
| Other services, such as BI Engine, Spark or machine learning | The owner of that feature |

Work on the one or two boxes that grew. Find the **day** it changed before you look for a cause.

### 2. Find who and what

Run `scripts/1_who_spends.sql`, then `scripts/2_expensive_queries.sql`. The second one groups queries that differ only in their values. So the small query that runs every five minutes becomes visible.

For each of the top ten, ask in this order:

1. Does anyone need the result? Ask the owner.
2. Does it have to run this often?
3. Does it read columns and days that it does not use?
4. Could one prepared table answer it for everybody?

Only then tune the SQL.

### 3. Read less

`LIMIT` does not help on a table without clusters. Naming the columns does. A constant filter on the partition column does. If the layout is the problem, continue with `bigquery-design`.

### 4. Look at the slots

Run `scripts/3_reservation_use.sql` in the administration project.

| Percent used | Meaning |
|---|---|
| Above 70% | Good |
| 40% to 70% | Normal for dashboards. Look at the maximum |
| Below 40% | Short single queries wake many slots, or the baseline is too large |

These limits are a rule of thumb. The autoscaler moves in steps of 50 slots, and by default each step is paid for at least one minute.

**On-demand or slots?** Run `scripts/4_on_demand_or_slots.sql`, **after** the waste from step 2 is gone. Otherwise you buy capacity for work that should not exist. The rule is in [decisions](references/decisions.md).

### 5. Look at storage

Run `scripts/5_storage_model.sql` and `scripts/6_tables_nobody_reads.sql`. Physical billing is cheap for data that compresses well and stays still. It is expensive for tables that are rewritten every day, because old versions are paid for up to 14 days.

### 6. Write the plan, and get a yes

For each change: what, saving, who may notice it, the way back, who decides. See the [example](references/example.md).

**These need the owner's approval:** quotas and byte limits in production, any reservation, baseline or assignment, every commitment, changing a storage model, and deleting or expiring data. A commitment runs for one or three years, and cannot be cancelled. The storage model cannot be changed again for 14 days.

### 7. Set limits that hold

- On-demand: a daily quota for the project **and** for each user. The default for a project is 200 TiB a day, which protects nobody.
- Each tool and job: `maximum_bytes_billed`.
- Editions: the maximum size of the reservation. This is the real cap.
- All: a label for team and tool on each job, and a billing budget. The budget only sends messages.

Check first who shares a limit. The user quota counts service accounts too, and it is the same number for all. A limit that is right for people can stop the nightly load.

### 8. Prove it

Compare full weeks with the same work: cost, number of queries, and waiting time. Use the billing report for the money.

## Done when

- Each box that grew has a cause, a day and an owner
- Every change has a measured result, or was undone
- The daily limit was tested once: somebody saw the message, and knew whom to ask
- It is written down what was not looked at, and which jobs hide their bytes

## Common mistakes

- Buying slots to repair a query that reads too much.
- Choosing the Standard edition for the price, and losing row policies, materialized views and folder assignments.
- Adding up `INFORMATION_SCHEMA.JOBS` and calling it the bill. Scripts are counted twice, and protected tables show nothing.
- Setting physical storage for the whole project at once.
- Assigning loads to a reservation without need. They were free before.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You compare prices, editions, storage models or limits |
| [references/failures.md](references/failures.md) | You see a sign, an error, or numbers that do not fit |
| [references/example.md](references/example.md) | You want to see a plan with numbers |
| `scripts/*.sql` | You need the numbers. Written from the official column lists. They need a BigQuery project |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
