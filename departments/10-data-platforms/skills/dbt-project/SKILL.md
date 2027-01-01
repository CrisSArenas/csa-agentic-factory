---
name: dbt-project
description: "Builds, reviews and repairs dbt projects: sources, staging and marts, materializations, incremental models, tests, contracts, CI with state and defer, and slow builds. Use when someone works with dbt models, sees a Compilation Error or Database Error, finds duplicates or missing rows in an incremental model, asks about full refresh, microbatch or slim CI, or wants to move from dbt v1 to v2 (Fusion)."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# dbt project

A dbt project rarely fails because of SQL. It fails because nobody wrote down what one row is, and because an incremental model keeps its old mistakes forever. So settle the row first, and treat every incremental model as a promise that needs proof.

## When to use

- A new dbt project, or new models in an existing one
- Wrong numbers, duplicates or missing rows in a model
- Builds or CI runs that take too long or cost too much
- The move to dbt v2
- Not for the table design itself. Use `data-model`
- Not for one slow query outside dbt. Use `sql-tuning`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `dbt parse`, `dbt compile`, `dbt ls`, reading `target/` and `logs/dbt.log` | Anything with a production target |
| `dbt build` in your own development schema, for selected models | `--full-refresh` on a shared table. It drops the table before it builds it again |
| `dbt test` on selected models | `dbt run-operation`, `dbt clone` into a shared schema, changes to snapshots |

Check the target before the first command: `dbt debug` shows the connection. A profile whose default is production is the most expensive mistake here. A test also costs warehouse time.

## Steps

### 1. Find out what you have

```
dbt --version
dbt parse
python scripts/project_check.py target/manifest.json
```

The version decides the rest. `pip install dbt` now gives **v2**. v1 is still supported. Commands and strictness differ, see [decisions](references/decisions.md). The script lists incremental models without a key, models without a uniqueness test and models that go around the staging layer.

Visible result: version, adapter, number of models, list of risks.

### 2. Write the contract of the model

One line each: one row is one **what**, the key, who reads it, how fresh it must be, what happens with late and corrected rows. If two people give two answers for the row, stop here and settle it.

### 3. Put it in the right layer

| Layer | Does | Does not |
|---|---|---|
| Source | Names the raw table, and how fresh it must be | |
| Staging, one model per source table | Renames, casts, removes exact duplicates | Join or aggregate |
| Intermediate | One clear step that several models need, or a change of the row | Get queried by people |
| Mart | One business thing, at its own row level | Exist twice for two teams |

Only staging uses `source()`. Everything else uses `ref()`. A fixed table name breaks the order of the build, the development schema and CI, all at once.

### 4. Choose how it is stored

Start with a **view**. Change it to a **table** when people wait for it, or when many models read it. Change it to **incremental** only when the table build is measured and too slow. Each step costs more care than the one before.

### 5. If it is incremental, answer four questions

1. **What is new?** Prefer the time of loading over the time of the event. Late events have an old event time and are lost without a message.
2. **How far back do we look again?** Measure how late rows really arrive, then take more than that.
3. **What replaces an old row?** A unique key without nulls, or a whole time range.
4. **How do we repair last month?** Write the command now, not on the day of the incident.

The strategies and their prices are in [decisions](references/decisions.md).

### 6. Test what would hurt

- Every model: the key is unique and not null. This is the minimum.
- Money and status columns: accepted values, and a total that matches the source.
- Difficult logic (windows, dates, long `case`): a **unit test** with small fixed rows. For an incremental model write two, one with `is_incremental` false and one with true.
- Public models: a **contract**. It checks names and types before the build. It does not check if the values are right.

`dbt build` runs tests between models, and a failed test skips everything behind it. So use `severity: warn` for what may wait until morning.

### 7. Check only what changed in CI

Keep the manifest of the last production run **outside** `target/`, for example in `state/`:

```
dbt clone --select state:modified+,config.materialized:incremental,state:old --state state/
dbt build --select state:modified+ --defer --state state/
```

The first line matters. Without it, an incremental model is built from zero in CI, the check is green, and the real incremental run fails at night. It pays off where the warehouse can clone without copying.

### 8. Prove it

- Run the same build twice. Counts and sums must not change.
- Compare one closed day with the source: rows, and one total.
- For an incremental model: compare it with a full build of the same range in a development schema.

### 9. Make it fast, last

Run `scripts/project_check.py` with `--run-results target/run_results.json`. Look at the two or three slowest models only. First ask if the model is needed, then if it must run this often, then if it reads too much. More threads help only when the models do not wait for each other.

## Done when

- One row, key, owner and freshness are written in the YAML file
- The second run changed nothing, and you show the numbers
- CI built the change, with incremental models in incremental mode
- The command that repairs old data is written down and was tried
- What you did not test is named

## Common mistakes

- Adding `distinct` to hide duplicates. The join is wrong, and the next column brings them back.
- Changing the logic of an incremental model without rebuilding the history. Old rows keep the old logic, and nobody sees the border.
- Trusting a green `unique` test. Missing rows are unique too.
- Setting `+full_refresh: true` somewhere and forgetting it.
- Introducing contracts and versions while the model still changes every week.
- Expecting `dbt build` to check the freshness of sources. It does not.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You choose a materialization, a strategy, a test type, or v1 or v2 |
| [references/failures.md](references/failures.md) | You have an error message or wrong numbers |
| [references/example.md](references/example.md) | You want to see a complete case |
| `scripts/project_check.py` | First look at a project. Reads files, no connection |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
