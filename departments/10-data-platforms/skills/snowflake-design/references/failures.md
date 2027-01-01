# Design failures: sign, cause, proof, repair

All queries here only read, unless it says **changes**. Replace the names.

## Wrong numbers

### Duplicates, although there is a primary key

- **Sign:** totals are a little too high, and the error grows after some loads.
- **Cause:** on standard tables, primary, unique and foreign keys are not enforced. Only `not null` and `check` are. Hybrid tables do enforce keys.
- **Prove:** count the key. Then count rows before and after each join of the slow or wrong query. The join where the count jumps has the duplicate.

```sql
select count(*) as all_rows, count(distinct customer_id) as customers
from prod_sales.cleaned.customers;
```

- **Repair:** decide which row wins, and write it into the build: `qualify row_number() over (partition by customer_id order by updated_at desc, loaded_at desc) = 1`. Then add the key test to the pipeline.
- **Trap:** adding a key with `rely` to "fix" it. That tells Snowflake to trust a promise that is broken.

### Two dashboards show two revenues

- **Cause:** each tool has its own formula, or one joins at another level of detail.
- **Prove:** compare both for one day and one shop, and go down until one single order differs.
- **Repair:** one definition in a published table or semantic view. Remove the formula from the tools, or it will return.

## Dynamic tables

### It is old, and there is no error

| Look at | Meaning |
|---|---|
| `target_lag` is `DOWNSTREAM`, and nothing reads from it | It never refreshes. Put a time on the last table |
| Its only reader uses `DYNAMIC_TABLE_REFRESH_BOUNDARY()` | That does not count as a reader. Give the table its own time |
| `scheduling_state` is suspended | Five failed refreshes in a row suspend it. Repair the first failing table in the chain, then resume |
| State `UPSTREAM_FAILED` | This table is healthy. Go up the chain |

Failures send no message by default. Create an alert on the day you create the table.

### Every refresh reads everything

- **Sign:** each refresh takes as long as the first, `refresh_action` is `FULL`.
- **Cause:** `AUTO` chose `FULL` at creation, and that stays so.
- **Prove:**

```sql
show dynamic tables like 'ORDER_LINES%' in schema prod_sales.cleaned
  ->> select "name", "refresh_mode", "refresh_mode_reason" from $1;
```

  The reason names the part, for example `Unsupported query operator type: SetOperationEXCEPT`.
- **Repair:** rewrite that part, often a subquery into a join. Then create it again with `refresh_mode = adaptive`, so that the next mistake fails at once instead of costing money. **Changes** data: it is rebuilt one time.

### It starts again from zero each night

- **Sign:** `refresh_action = 'REINITIALIZE'`. The column `reinit_reason` says why.
- **Cause:** something replaced a source: `create or replace table` in a job or in dbt, a dropped and added column, a new masking or row policy on the source, or a changed definition.
- **Repair:** load with `insert overwrite` or `merge` and keep the object. With a full overwrite, add a true primary key with `rely` to the source, so that only changed rows count. If a tool must replace it, suspend before and resume after, and set a larger `initialization_warehouse`.
- **Know:** a stream on that dynamic table then returns everything as deleted and inserted.

### It cannot be created in parts, because of a policy

- **Sign:** `Query contains context functions on which change tracking is not supported.`
- **Cause:** a row access or masking policy on the source asks who is reading.
- **Repair:** put the policy on the dynamic table instead of the source, or accept `FULL`. Ask the governance owner first. Between the two steps, data could be open.

### It fails after a pause

- **Cause:** it was suspended longer than the sources keep their history.
- **Repair:** create it again. For planned long pauses, raise the retention of the sources first.

## Speed

### The clustering key costs money and helps nobody

- **Prove:** compare `partitions_scanned` with `partitions_total` for the real queries, before and after. If the filter columns are not in the key, nothing changed.
- **Repair, changes:** `alter table ... drop clustering key`. This stops the billing for new data. See `snowflake-cost` for the history of credits.

### A filter on the date reads the whole table

- **Cause:** the date is stored as text, a function hides the column, or the rows arrive in random order.
- **Repair:** a real `date` or `timestamp` column. Filter on it directly: `where order_ts >= '2026-12-01'`, and not `where to_char(order_ts, 'YYYY-MM') = '2026-12'`. For one big load, sort by date while inserting.

### Values inside JSON are slow

- **Cause:** dates and numbers inside a `variant` are kept as text.
- **Repair:** pull the columns that people filter or join on into real columns in the cleaned layer. Keep the rest as it is.

## Clones and environments

| After cloning a database | Why | Do |
|---|---|---|
| Readers of production can read the clone's tables, as soon as somebody grants usage on the database | Grants on objects inside are copied. Only those on the database itself are not | Check grants, before you open it |
| A masked column is suddenly readable | The mask came from a tag on the old database or schema | Set the tag on the new database, or keep the tag, policy and table together |
| Files are loaded twice into **production** | A cloned pipe names its table with the production database | Do not resume it. Write pipe definitions without the database name |
| Nothing runs | Tasks, alerts and pipes are stopped in the clone | Correct. Start only what the test needs |
| Streams are empty | Unread changes are not reachable in a clone | Fill test data again |
| Clustering does not run | It is suspended in the clone | Leave it, unless you test clustering |
| `Object 'T_SALES' already exists` during the clone | Somebody renamed or replaced a table at that moment | Clone when no releases run |

A clone of production is production data. Same rules, same deletion duties.

## Recovery

### A transient table is gone

- **Cause:** at most one day of Time Travel and no fail-safe.
- **Repair:** `undrop` within that day, or build it from the source. If nobody knows how to build it, it should have been permanent.

### Files of an Iceberg table are damaged

- **Cause:** on an external volume, Snowflake has no fail-safe, and other tools can write to the folder.
- **Repair:** from the versions in your cloud storage, if you switched them on. Check that today, not on the day you need it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
