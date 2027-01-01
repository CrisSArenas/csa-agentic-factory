# Decisions in a dbt project

## Which dbt?

| | dbt v1 | dbt v2 |
|---|---|---|
| What it is | The Python version. Apache 2.0 | A new engine written in Rust. Older texts call it Fusion |
| Package | The v1 packages | `dbt`, free to use, with its own product license. `dbt-oss` is the Apache 2.0 version with fewer features |
| Wrong keys in YAML | Mostly ignored without a message | An error while parsing |
| Missing macro, variable or generic test | Found while compiling | Found while parsing |
| Deprecated features | Warnings | Gone |
| Supported | Yes, still | Yes. New features will come here only |

**Choose v2** for a new project, if its list of supported warehouses has yours. **Stay on v1** when your adapter or an important package is not ready. If your company has rules about licenses, show them the license page before you install.

**The way from v1 to v2:**

1. Solve all deprecation warnings. `dbt-autofix` repairs many of them.
2. On v1.12, test with `--use-v2-parser`. It changes only the parsing. It is marked beta.
3. Run both versions next to each other. Both write manifest version 12, so `state:modified` and `--defer` work across them.
4. Move one job, compare the tables, then move the next one.

In jobs, replace `--models` and `-m` with `--select`, and remove `--partial-parse`.

## How is the model stored?

| Choose | When | Price |
|---|---|---|
| `view` | Staging, light logic, small data | Each reader pays again |
| `ephemeral` | A small step that only one or two models use | You cannot query it when you search for an error |
| `table` | People or many models read it | Built completely each time |
| `incremental` | The table build is measured and too slow | You own late rows, changed columns and rebuilds from now on |
| `snapshot` | The source overwrites rows, and someone needs the history | It sees only the state at each run. It can never be rebuilt |

A rule of thumb: if the complete build takes less than a few minutes and runs a few times per day, stay with `table`.

## Which incremental strategy?

```
Are rows ever changed or sent again?
|-- no, and the loader guarantees it     -> append
`-- yes
    |-- Does each row have a reliable time, and is the table large?
    |   |-- yes, and each time range can be calculated alone -> microbatch
    |   `-- no                                               -> merge, with a unique key
    `-- Do you always replace whole days or partitions?      -> insert_overwrite, or delete+insert
```

| Strategy | Good | Watch |
|---|---|---|
| `append` | Cheapest | A second run adds everything again |
| `merge` | Updates single rows | Compares with the whole target, unless `incremental_predicates` limit it. Deleted source rows stay |
| `delete+insert` | Replaces everything that has the same key. The key may be a day | A row that moved to another day stays in the old one, if that day is not loaded again |
| `insert_overwrite` | Replaces partitions. Ignores `unique_key` | A partition with half of its rows replaces a complete one |
| `microbatch` | One query per hour, day, month or year. Failed batches are repeated alone with `dbt retry` | See below |

Not every adapter has every strategy. Look at the table in the docs.

**Before you choose `microbatch`:**

- `event_time`, `begin` and `batch_size` are required.
- Each large parent needs `event_time` too. Otherwise every batch reads the whole parent.
- `lookback` is 1 batch by default. Set it from the lateness that you measured.
- All times are treated as UTC.
- Set `full_refresh: false`. Repair a range with `dbt run --select MODEL --event-time-start A --event-time-end B`. Both are needed.
- Running totals need the batches in order. Set `concurrent_batches: false`, or calculate them in a later model.

**Limits for `merge` can cause duplicates.** If the predicate looks at the last 7 days of the target, and a correction arrives for day 10, the old row is not found, and the correction is inserted as a second row. The predicate must reach further back than the latest correction.

## What if columns change?

| `on_schema_change` | What happens |
|---|---|
| `ignore` (default) | A new column does not appear. A removed column lets the run fail |
| `fail` | The run stops. Honest, and good for public models |
| `append_new_columns` | Added. Old columns stay |
| `sync_all_columns` | Added and removed, and types are changed. This can lose data |

None of them fills the new column in **old** rows. For that you need an update or a full refresh. Contracts allow only `append_new_columns` or `fail` on incremental models.

## Data test, unit test, contract or check?

| You want to know | Use | When it runs |
|---|---|---|
| Is the data as we believe? | Data test | After the model is built |
| Is my logic right in difficult cases? | Unit test | Before the build, in development and CI. Leave it out in production |
| Will the columns stay as promised? | Contract | During the build |
| Does the project follow our rules? | Check (v2), such as "each model has a description" | Before anything runs |
| Has the source arrived? | `dbt source freshness`, or `dbt freshness` in v2 | As a separate step |

Constraints in a contract are not equal everywhere. On Snowflake, BigQuery, Redshift and Databricks, `not_null` is enforced, but `primary_key` is information only. Keep the `unique` test.

## Defer, clone or dbt State?

| | What it does | Price |
|---|---|---|
| `--defer` | Reads missing parents from production | Free. Tests can mix two environments |
| `dbt clone` | Creates copies or pointers in your schema | Some compute. Without zero-copy cloning you only get views |
| dbt State | dbt decides per model to skip, clone or build | A paid service with login. Calculate it against the warehouse cost that you save |

`state:modified` does not see everything. A changed value of `var` or `env_var` is not noticed, and neither are seeds above 1 MiB, unless the path changes. Select those by hand.

## Two tools of the maker

dbt Labs publishes an MCP server and its own agent skills. Use them when they are installed. They know the project and the platform. They do not know what one row means in your company.

## Checked

Checked on 2026-12-31: [upgrade to v2](https://docs.getdbt.com/docs/dbt-versions/dbt-upgrade/upgrading-to-v2), [v1.12](https://docs.getdbt.com/docs/dbt-versions/dbt-upgrade/upgrading-to-v1.12), [licenses](https://docs.getdbt.com/docs/dbt-licensing), [strategies](https://docs.getdbt.com/docs/build/incremental-strategy), [microbatch](https://docs.getdbt.com/docs/build/incremental-microbatch), [incremental models](https://docs.getdbt.com/docs/build/incremental-models), [contracts](https://docs.getdbt.com/docs/mesh/govern/model-contracts), [unit tests](https://docs.getdbt.com/docs/build/unit-tests), [snapshots](https://docs.getdbt.com/docs/build/snapshots), [build](https://docs.getdbt.com/reference/commands/build), [clone](https://docs.getdbt.com/reference/commands/clone), [clone in CI](https://docs.getdbt.com/best-practices/clone-incremental-models), [limits of state](https://docs.getdbt.com/reference/node-selection/state-comparison-caveats), [dbt State](https://docs.getdbt.com/docs/deploy/dbt-state-about), [MCP server](https://docs.getdbt.com/docs/dbt-ai/about-mcp).

Not connected to or approved by dbt Labs or Fivetran.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
