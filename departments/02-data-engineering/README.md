# 02 Data engineering

Moves, shapes and protects data so that people can trust it.

| You want to | Use |
|---|---|
| Design tables | `data-model` |
| Load data on a schedule | `build-pipeline` |
| React within seconds | `streaming` |
| Trust the numbers | `data-quality` |
| Speed up a query | `sql-tuning` |
| Change a table in use | `schema-change` |
| Repair or reload the past | `backfill` |
| Protect personal data | `data-privacy` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the data-model skill. We want to answer these five questions: ...

> Use the data-quality skill for TABLE. Which wrong number would hurt us most, and would we notice it?

> Use the backfill skill. The rule for WHAT changed on DATE. Old rows must follow. Show me the range and the trial first.

> Use the data-privacy skill. Where do we store data about people, and do we need all of it?

## The agents

| Agent | Job |
|---|---|
| `data-lead` | Plans data work from the question a person must decide, splits it between modeling, pipelines, checks and tuning, and keeps one definition for each shared number. |
| `data-modeler` | Designs tables that answer questions without traps: what one row is, proven keys, history only where it is needed, shared numbers and names. |
| `data-quality-checker` | Finds out whether data can be trusted and why a number is wrong: compares it with an outside source, looks at shape and jumps, traces the first wrong layer, and leaves a few checks that were proven to fire. |
| `pipeline-builder` | Builds data loads that can be repeated without harm: batch or stream, late and doubled data, refused rows, safe publishing and backfills, with a page for the night. |
| `sql-tuner` | Makes slow or costly queries fast by reading the plan, removing work and proving the result is unchanged, and removes useless indexes. |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `TABLES.md` | `data-model` |
| `DATA-LIST.csv` | `data-privacy` |
| `CONTRACT.yaml` | `data-quality` |

## Install only this department

In Claude Code:

```
/plugin install csa-data-engineering --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
