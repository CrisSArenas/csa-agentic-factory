# Decisions about Databricks cost

Prices are not in this kit. They depend on cloud, region, edition and contract, and they change. Read them from `system.billing.list_prices` or the official price page.

## What is paid how

| You use | Databricks bills | The cloud provider bills |
|---|---|---|
| Classic clusters, classic and pro warehouses | DBUs while they run, also when idle | Machines and disks, also when idle |
| Serverless jobs, pipelines, warehouses | DBUs | Normally nothing for these machines. Check your own bill |
| Storage of your tables | Nothing extra, if it is in your own storage account | Storage and requests |

So never compare DBUs of classic with DBUs of serverless. Compare **the whole price of one run**, from both bills.

## Which compute for which work?

| Work | Cheapest good choice | Mistake to avoid |
|---|---|---|
| Scheduled jobs | Serverless in standard mode, or job compute | All-purpose compute: it is made for people, and it stays on |
| Many short queries from people | Serverless warehouse with a short auto stop | One large warehouse for each team |
| Exploring in notebooks | Serverless, or one shared cluster with auto termination | One cluster for each person, always on |
| Very long and steady work | Classic can be cheaper. Measure both | Deciding by opinion |
| Work that can be interrupted | Spot machines for workers | Spot for the driver of a long run |

**Standard or performance mode?** Both run on the same serverless platform with the same price for a DBU. Standard uses fewer of them, and starts after about 4 to 6 minutes. Good for work at night. Bad for a job that runs every 5 minutes. Switch the real job, and compare DBUs per run after several normal runs. Do not start extra runs for the test: they can write data twice.

## How long may compute wait?

| Compute | Default or limit | Start with |
|---|---|---|
| Cluster for people | You may set 10 to 43,200 minutes. `0` means **never** | 30 minutes |
| Serverless warehouse | 10 minutes. 5 is the lowest in the UI, 1 by API | 5 to 10 minutes |
| Pro and classic warehouse | 45 minutes. 10 is the lowest | 10 to 15 minutes, because starting takes longer |

Calculate it. Waiting costs: number of pauses x the smaller of (pause, stop time) x price for an hour. Example: a dashboard asks every 30 minutes for 10 hours, and a query takes 1 minute.

```
Auto stop 45:  never stops      = 600 minutes paid
Auto stop 10:  20 x (1 + 10)    = 220 minutes paid
Auto stop  5:  20 x (1 + 5)     = 120 minutes paid
Work that was really done       =  20 minutes
```

Then ask the better question: must the dashboard ask every 30 minutes?

## Larger, or more clusters, for a warehouse?

- Queries **wait** for free capacity (`waiting_at_capacity_duration_ms` is high): more clusters, not a larger size. A rule from the docs is one cluster for about 10 queries at the same time.
- One query is slow and **writes to disk** (`spilled_local_bytes` is high): a larger size, or a better query.
- Neither: one size smaller, and compare a full week.

## How to give costs a name

| Work | Method | It does not cover |
|---|---|---|
| Classic clusters and jobs | Custom tags, forced by a compute policy | Serverless |
| SQL warehouses | Tags on the warehouse | Who asked inside a shared warehouse. For that there is `system.billing.attributed_cost` (Beta) |
| Serverless notebooks, jobs, pipelines, endpoints | Serverless usage policy | Classic. Old jobs also do not get it by themselves |
| Everything else | The workspace, or the product | |

Two traps: if a person has several usage policies and chooses none, the **first in the alphabet** is used. So `a_marketing` collects the costs of other people. And tags are plain text that may be copied around the world. No names of people or customers.

Keep it to three keys: `team`, `product`, `environment`. More will not be kept up to date.

## Which limit stops what?

| Tool | Stops something? | Good to know |
|---|---|---|
| Budget | **No.** It sends mail. Only budgets for the AI gateway can block | List price, without your discount. The mail can be up to 24 hours late |
| Compute policy | Yes, before the start | Limits DBUs per hour, auto termination and machine types. Clusters that already run go on |
| Auto termination, auto stop | Yes, when nothing happens | A small query every few minutes keeps it awake |
| Timeout of a job | Yes | The best protection against a run that hangs |
| Serverless rate limit (Beta) | Limits how far it grows | It does **not** limit the total cost |

So the answer to "we have a budget, so nothing can happen" is no. Put a timeout and a policy next to it.

## List price or real cost?

| Table | Shows |
|---|---|
| `system.billing.usage` | DBUs and other units. Must be multiplied by a price |
| `system.billing.list_prices` | List prices with start and end time. `pricing.effective_list.default` includes offers that count for everybody |
| `system.billing.cost` (Beta) | Dollars, also with your discount and with extra charges. Empty for the discount with some reseller contracts |

Join prices by product name, cloud **and** time. Without the time, each price change doubles the rows.

## Checked

Checked on 2026-12-31 in the official docs: [usage table](https://docs.databricks.com/aws/en/admin/system-tables/billing), [price table](https://docs.databricks.com/aws/en/admin/system-tables/pricing), [cost table](https://docs.databricks.com/aws/en/admin/system-tables/cost), [cost by query](https://docs.databricks.com/aws/en/admin/system-tables/attributed-cost), [budgets](https://docs.databricks.com/aws/en/admin/account-settings/budgets), [usage policies](https://docs.databricks.com/aws/en/admin/usage/budget-policies), [tags](https://docs.databricks.com/aws/en/admin/account-settings/usage-detail-tags), [performance modes](https://docs.databricks.com/aws/en/compute/serverless/performance-modes), [warehouse settings](https://docs.databricks.com/aws/en/compute/sql-warehouse/create), [automatic termination](https://docs.databricks.com/aws/en/compute/clusters-manage), [compute policies](https://docs.databricks.com/aws/en/admin/clusters/policy-definition), [compute tables](https://docs.databricks.com/aws/en/admin/system-tables/compute), [query history](https://docs.databricks.com/aws/en/admin/system-tables/query-history), [table care](https://docs.databricks.com/aws/en/admin/system-tables/predictive-optimization).

Not confirmed on these pages: that serverless never creates a line for machines on the cloud bill. So look at your own bill, including network traffic.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
