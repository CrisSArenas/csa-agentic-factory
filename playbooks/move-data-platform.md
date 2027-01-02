# Playbook: move a data platform

**Result:** reports come from the new platform, the numbers are the same, and the old one is switched off.

## Say this to begin

```
Use the move-data-platform playbook. From WHAT to WHAT, because WHY, WITH A NUMBER.
The old contract ends on DATE. These reports may never be wrong: WHICH.
Begin with the list of what nobody uses.
```

## The steps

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

## The three numbers that decide

| Number | Why |
|---|---|
| Share of tables nobody has read for a year | Each one that stays behind costs nothing to translate, test and run |
| Differences that are not explained | The only honest measure of progress. Not "tables copied" |
| Cost of a month with both platforms | It makes the end date real |

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| "80 percent done" for half a year | The easy tables came first | The hardest report next, with its owner at the table |
| The numbers differ by 0.3 percent | Rounding, empty values, time zones, or the old side was wrong | One day, one customer, line by line. Write the reason down |
| People keep using the old reports | Nobody has signed for the new ones | One owner for each report, a date, then the old one is closed |
| The new platform is more expensive | Everything was copied as it was | Step 9: what runs too often, what reads too much? |
| At the end a spreadsheet stops working | It was connected directly | Look into the log of the **old** platform: who still asks? |
| Rights are open "for now" | They were to come later | Step 4 comes before the first real table |

## Rules that save months

- Do not improve and move at the same time. Then no number can be compared
- Move by business area, and not by kind of object. After each part, one group works only on the new side
- The switch happens in one place, such as a view, and not in 300 reports

## What you have at the end

Reports with a signature, a comparison without open questions, one platform on the invoice, and a much shorter list of tables.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
