# dbt failures: sign, cause, proof, repair

Start with the type of the error. It tells you how far dbt came.

| Type | dbt was | Look at |
|---|---|---|
| `Runtime Error` | Starting: project file, profile, connection | `dbt debug`, `profiles.yml` |
| `Compilation Error` | Reading Jinja and YAML | The file and line in the message |
| `Dependency Error` | Building the graph | A circle of `ref()` |
| `Database Error` | Running SQL in the warehouse | The compiled file in `target/`, and the end of `logs/dbt.log` |

Copy the compiled SQL into your SQL tool and run it there. Searching for a SQL error in the Jinja file wastes the most time.

## A. It does not build

| Sign | Cause | Proof and repair |
|---|---|---|
| `depends on a node named 'X' which was not found` | Typing error, the model is disabled, or its package is missing | `dbt ls --select X`. Look for `enabled: false` |
| It works in v1, and fails while parsing in v2 | v2 finds missing macros, variables and tests earlier, and refuses unknown YAML keys | Read it as a list of old mistakes. `dbt-autofix` first, the rest by hand |
| `invalid identifier` or `column ... does not exist` in `dbt seed` | The columns of the CSV file changed, but the table did not | `dbt seed --full-refresh --select SEED`. **Changes** the table |
| A model is `SKIP` | Something before it failed, or a test on it did | Read the **first** error of the run. All others follow from it |
| Everything goes to a schema like `prod_marts` | dbt joins the target schema and the custom schema | This is by design. Change it only with `generate_schema_name`, and never so that developers write into the same schema |
| `dbt retry` does nothing | The run failed before the first model, so there is nothing to repeat | Run the full command again |

## B. The numbers are wrong

### Too many rows

| Cause | Proof |
|---|---|
| Incremental model without `unique_key`. Most adapters then only append | Count rows per key. Duplicates appear on days when the job ran twice |
| Null in one part of the key. Null never equals null, so the row is always new | `select count(*) from MODEL where KEY_PART is null` |
| A join that multiplies | Count the rows before and after each join. Compare the count with the count of distinct keys |
| A limit on the `merge` that does not reach back far enough | The duplicate keys have very different dates |

**Trap:** the failed `unique` test points to the mart, but the cause is often two layers earlier. Test the key in each parent, and stop at the first bad one.

### Too few rows

| Cause | Proof |
|---|---|
| Late rows. The filter takes only rows with a newer **event** time than the newest one in the target | The missing rows were loaded later than others with a newer event time |
| `>` instead of `>=` in the filter | Only rows with exactly the time of the border are missing |
| An inner join with a dimension that is loaded later | The keys of the missing rows are not in the dimension at the time of the run |
| `where` on a column of the right table after a left join | It turns the left join into an inner join. Compare the counts |
| `insert_overwrite` with an incomplete partition | The day has fewer rows than yesterday, when it was still right |

**Trap:** all tests are green. `unique` and `not_null` cannot see missing rows. Only a comparison with the source can.

### Old rows differ from new ones

The logic was changed, but the table was not rebuilt. **Proof:** calculate one old day with today's SQL in a development schema, and compare. **Repair:** rebuild the range, or the table. Ask first: history in reports will change.

### A snapshot has strange history

- One state per run, and no more. If a row changed three times between two runs, two states are lost for good.
- Deleted rows stay "current", because `hard_deletes` is `ignore` by default. Switching this on for an old snapshot does not repair the past. dbt does not migrate the table for you.
- `--full-refresh` does not touch snapshots. Dropping the table does, and then only a backup can bring it back.

## C. An incremental run fails, a full one works

| Sign | Cause | Repair |
|---|---|---|
| The merge complains about duplicate rows, or more than one match | The **new** rows have the same key twice | Keep the newest row per key before the merge. Then ask why the source sends two |
| An error about columns after a release | `on_schema_change` is `fail`, or a column was removed with `ignore` | Decide on purpose. See [decisions](decisions.md) |
| A contract error that names a column | The type or name differs from the YAML file | Change the side that is wrong. For public models a new version is the honest way |
| Green in CI, red at night | CI built the model from zero, because the table did not exist there | Clone first, then build |

## D. CI and state

| Sign | Cause | Repair |
|---|---|---|
| dbt warns that the saved manifest was not found | `--state` points to `target/`, and dbt has just overwritten that file | Keep the production files in another folder |
| `state:modified` selects almost everything | A macro that many models use was changed, or the settings differ between environments | This is right for the macro. For settings, use the newest v1 or v2, which compare the unrendered values |
| A `relationships` test fails only in CI | With `--defer`, one side comes from production and the other from your schema | Build both sides, or leave this test out of CI |
| The manifest is older than production | The state was saved from a failed or partial run | Save it only after a complete, green production run |

## E. It is slow

| Sign | Cause | Repair |
|---|---|---|
| One model takes most of the time | Look at its plan in the warehouse | `sql-tuning`, then maybe incremental |
| The threads are idle | A long chain: each model waits for the one before | Shorten the chain. More threads do not help |
| The incremental run is as slow as the full one | The filter is applied after the joins, or the merge reads the whole target | Filter in the first step. Add `incremental_predicates` |
| Microbatch is slower than before | A large parent has no `event_time` | Add it to the parent. The script finds these |
| Tests cost more than models | Hundreds of small queries | `--batch-tests` in v2 puts simple `unique` and `not_null` tests together. Remove tests that repeat the parent |
| Everything waits for views | Views on views on views | Make the one in the middle a table |

Messages and defaults were compared with the dbt pages that are listed in [decisions](decisions.md). The text of a `Database Error` comes from your warehouse, so it differs.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
