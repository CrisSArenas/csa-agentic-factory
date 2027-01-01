# Decisions in a platform migration

## Move, translate, or build new?

| Way | Do it for | Price |
|---|---|---|
| **Retire** | Not read for a year, or doubled | A talk with the owner |
| **Move as it is** | Raw data, simple tables, history | Little work. Old habits come along |
| **Translate** | Reports and logic that people trust | Testing. Numbers must be equal |
| **Build new** | Logic that nobody understands, or that uses features which do not exist over there | Most expensive. Equality cannot be tested, so the owner must accept new numbers |
| **Leave it, for now** | It ends next year anyway, or law holds it there | A connection between both sides, with an end date |

A healthy plan begins with "retire", and "build new" is the exception. If more than a quarter is "build new", it is not a migration, but a new product. Then plan it like one. This share is a rule of thumb.

## Big switch, or waves?

| | One weekend | Waves |
|---|---|---|
| Good for | Below some hundred tables, one team, few users | Everything larger |
| Danger | One mistake stops everybody | Two systems for months, and data that must go both ways |
| Needs | A rehearsal with the full size | A bridge: who feeds which side, until when? |

**The bridge.** During the waves, tables on one side need data from the other. Rule: data flows in **one** direction, from the old to the new. If something must go back, it needs its own name, an owner and an end date.

## How does the history get over?

| Size, and network | Way |
|---|---|
| Up to some TB | Export as Parquet into object storage, then load |
| Very large | The same, in parts by month, with a list of what is done. Or a device of the provider |
| The new side can read the old storage | First read it there, and move it later |

Calculate the time before you promise it: 60 TB with 2 Gbit per second in practice = 60,000 GB / 0.25 GB = 240,000 s = 2.8 days. Exporting from a busy old system is often slower than the network. Measure with 1%.

Write a control file for each part: rows, sum of one number, smallest and largest date. Then you know the same evening if the copy is complete.

## How are changes kept in step?

| Way | When |
|---|---|
| Load both sides from the same source | The best. Both are independent |
| Changes from the old side to the new (by time or by change log) | The source cannot send twice. But mistakes of the old side come along |
| The app writes to both | Avoid it. If one fails, they differ |

## How long do both run?

| Kind | Time |
|---|---|
| Daily reports | 2 to 4 weeks without an unexplained difference |
| Financial numbers | At least one month-end, and better a quarter |
| Reports for the end of the year | Run last year again on both sides |

These are common values. The owner of the number decides.

## When is "equal" equal enough?

Agree **before** you compare:

| Kind | Rule |
|---|---|
| Keys, numbers of rows, money | Exactly equal |
| Averages, ratios | 0.1%, for example |
| Estimates, such as `APPROX_COUNT_DISTINCT` | Do not compare. Use the exact count for the test |
| Random samples, models | Compare the input, and not the output |

A difference that somebody explains is not yet accepted. It needs a name and a date in `accepted.csv`. If it changes later, the script reports it again.

## The switch

| Question | Good answer |
|---|---|
| Where is it switched? | In one place: a view, an alias, one connection |
| Until when can we go back? | As long as the old side is still loaded. At least one business cycle |
| Who decides, at 2 in the morning? | One name |
| What do we look at? | Five numbers, and the three most important reports |
| What do we do with reports that we do not know? | Read-only on the old side, and its log shows who still comes |

## Money

Count all of it: double running, people, training, network, tools, and the parts that the new platform bills separately. Test with the **real** load for a week. And plan who looks at the cost from the first day: `snowflake-cost`, `databricks-cost` or `bigquery-cost`.

## Guides of the platforms

Each maker has its own guide and tools for translating SQL and checking data. Use them for the syntax. They will not tell you what to retire.

Checked on 2026-12-31: [BigQuery](https://docs.cloud.google.com/bigquery/docs/migration/migration-overview), [Databricks](https://docs.databricks.com/aws/en/migration/), [Snowflake](https://docs.snowflake.com/en/migrations/README). The method in this kit is our own. It does not come from these pages.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
