# Playbook: cut the bill

**Result:** the monthly bill is lower, nobody is waiting longer, and it does not grow back in silence.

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

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
