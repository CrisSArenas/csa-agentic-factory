# Playbook: move a data platform

**Result:** reports come from the new platform, the numbers are the same, and the old one is switched off.

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Why, and what does it cost today? | `platform-migration`, `data-platform-lead` | A number for before |
| 2 | List everything, and who uses it | `platform-migration` | Unused things are marked for deletion |
| 3 | Choose the target | see below | Reasons in the `decision-log` |
| 4 | Rights and personal data | `data-privacy`, and the governance skill of the platform | The table of rights is approved |
| 5 | One small, complete way first | `platform-migration` | From the source to one report |
| 6 | Move the tables, in groups | `backfill`, `data-quality` | Sums and rows agree |
| 7 | Both side by side | `data-quality-checker` | Differences are explained, one by one |
| 8 | **Ask:** switch over? | owner | Yes, for each group |
| 9 | Look at the cost after the first weeks | the cost skill of the platform | Compared with step 1 |
| 10 | **Ask:** switch off the old one? | owner | Backup kept, rights removed |

| Target | Skills |
|---|---|
| Databricks | `databricks-lakehouse`, `databricks-jobs`, `databricks-governance`, `databricks-cost` |
| Snowflake | `snowflake-design`, `snowflake-pipelines`, `snowflake-governance`, `snowflake-cost` |
| BigQuery | `bigquery-design`, `bigquery-cost` |
| Fabric | `fabric-lakehouse` |

**The most expensive state is both platforms at the same time.** Fix the date for step 10 at the start.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
