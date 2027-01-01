# Decisions on Redshift

## Provisioned or Serverless?

| Choose Serverless | Choose provisioned |
|---|---|
| Work comes in waves, with real pauses | It is busy most of the day, and you can plan it |
| A new project with unknown needs | You need priorities between queues |
| Development and test | You want to control node type and maintenance window |
| A second team needs its own compute on shared data | You already have reservations |

**How they bill:** Serverless counts RPU hours by the second while queries run, at least 60 seconds each time. A provisioned cluster costs for every second that it is not paused. So calculate the busy hours:

```
Serverless per month = busy hours x average RPU x price of one RPU hour
Provisioned per month = 730 hours x nodes x price of one node hour
```

Take the prices of your region from the price page. Use `scripts/1_where_time_goes.sql` for the busy hours. An hour with one query each minute is a busy hour.

**Serverless settings that matter:**

| Setting | Does | Know |
|---|---|---|
| Base capacity | Where each query starts. Default 128 RPU, possible from 4 | One RPU is 16 GB of memory. Below 32 RPU there are limits for stored data |
| Maximum capacity | Highest level for scaling | Protects the speed of spending |
| Usage limit in RPU hours | For a day, week or month: log, message, or switch off user queries | Protects the sum. The last action stops your users |
| Query limits and queues | Stop long queries by role or group | Changing them restarts the database. Queues cannot be switched off again |

Health checks of a connection pool count as queries. One `select 1` each minute can keep the meter running all night.

**Node types:** for provisioned clusters AWS recommends RG or RA3. Both keep data in managed storage that is paid separately. RG also reads files in S3 with its own compute, and there is no extra charge for the scan. On RA3 such queries use Redshift Spectrum and are billed by the data they scan.

## Distribution

Ask in this order:

1. Is the table small, or unclear? `AUTO`.
2. Which **one** large join matters most? Give both tables that join column as the key.
3. Does the column have very many values, about equally often, and few nulls? If not, take the next best join, or `EVEN`.
4. Will the rows **after the usual filter** still be spread? A date fails here.
5. Is it a dimension of middle size that joins with everything and changes rarely? `ALL` is possible. It costs storage and load time on every node.

| Style | Good | Price |
|---|---|---|
| `AUTO` | Redshift watches and changes it | It may need days of real queries to learn |
| `KEY` | The join needs no network | One popular value fills one slice |
| `EVEN` | Never uneven | Every join moves data |
| `ALL` | Each join is local | Each write happens on every node |

Check after loading: `skew_rows` in `scripts/3_tables.sql`. Nulls and "guest" values are the usual reason for a full slice.

## Sort key

| Situation | Choose |
|---|---|
| Nothing special known | `AUTO`. It can also sort by filters that come back often |
| Almost every query asks for a period | Compound, with the time first |
| Always the same customer or tenant, then a period | Compound: tenant, then time |
| Two big tables, always joined on one column | The same column as distribution and sort key, for a merge join |
| Interleaved | Only for a proven case. Never on dates or growing numbers. No concurrency scaling, no data sharing, and slow vacuum |

A compound key helps only queries that use its **first** column. So the fourth column is almost always useless.

## By hand, or automatic?

Keys set by hand switch the automation off for that table. Proposals still appear in `svv_alter_table_recommendations`. Go back with `alter table ... alter diststyle auto` and `alter sortkey auto`. The existing layout stays until Redshift finds something better.

If several warehouses share a table, queries of all of them influence the choice. A consumer with strange queries can be excluded.

## Vacuum and analyze

| Task | Automatic | By hand, when |
|---|---|---|
| Remove deleted rows | Yes, in quiet times | After a large delete, or if the cluster is never quiet |
| Sort | Yes, where queries need it | After a large load, if `vacuum_sort_benefit` is high |
| Statistics | Yes, in quiet times | In the load job, after a table changed a lot and before the next step reads it |
| Reindex | No | Interleaved tables only |

A cluster that is busy all day and night has no quiet time. Then the automation falls behind. Either allow extra compute for it, and set a usage limit, or plan a window.

`vacuum` stops sorting when a table is 95% sorted. That is by design.

## Workload

| Problem | Tool |
|---|---|
| Short queries wait behind long ones | Short query acceleration. On by default in new parameter groups |
| The load is more important at night, the dashboards by day | Automatic workload management with priorities |
| Peaks with many users, one hour a day | Concurrency scaling for that queue, with a usage limit |
| One query kills everybody | A monitoring rule: first `log`, after a week `abort` |
| Two teams disturb each other each day | Separate warehouses with data sharing |

Manual workload management with slots and memory shares is for teams that measure it every month. Rules do not stop `copy`, `vacuum`, `analyze` or `alter`.

Concurrency scaling cannot help with interleaved tables, temporary tables, or writes into tables with `ALL` or identity columns.

## Keep data inside, or in S3?

| Inside | In S3 |
|---|---|
| Joined and filtered many times a day | Old or raw, read sometimes |
| Needs updates and deletes | Read by other engines too |
| | Large fact history, with partitions by date |

For files: Parquet, 64 MB or more each, partitions by the usual filter, and the number of rows in the table properties (`numRows`). Otherwise the planner believes that the external table is the larger one, always.

## Checked

Checked on 2026-12-31: [distribution styles](https://docs.aws.amazon.com/redshift/latest/dg/c_choosing_dist_sort.html), [choosing distribution](https://docs.aws.amazon.com/redshift/latest/dg/c_best-practices-best-dist-key.html), [sort keys](https://docs.aws.amazon.com/redshift/latest/dg/t_Sorting_data.html), [interleaved](https://docs.aws.amazon.com/redshift/latest/dg/t_Sorting_data-interleaved.html), [automatic table optimization](https://docs.aws.amazon.com/redshift/latest/dg/t_Creating_tables.html), [vacuum](https://docs.aws.amazon.com/redshift/latest/dg/t_Reclaiming_storage_space202.html), [analyze](https://docs.aws.amazon.com/redshift/latest/dg/t_Analyzing_tables.html), [automatic workload management](https://docs.aws.amazon.com/redshift/latest/dg/automatic-wlm.html), [monitoring rules](https://docs.aws.amazon.com/redshift/latest/dg/cm-c-wlm-query-monitoring-rules.html), [concurrency scaling](https://docs.aws.amazon.com/redshift/latest/dg/concurrency-scaling.html), [short queries](https://docs.aws.amazon.com/redshift/latest/dg/wlm-short-query-acceleration.html), [query plan](https://docs.aws.amazon.com/redshift/latest/dg/c_data_redistribution.html), [Spectrum](https://docs.aws.amazon.com/redshift/latest/dg/c-spectrum-external-performance.html), [constraints](https://docs.aws.amazon.com/redshift/latest/dg/t_Defining_constraints.html), [Serverless compared](https://docs.aws.amazon.com/redshift/latest/mgmt/serverless-console-comparison.html), [Serverless capacity](https://docs.aws.amazon.com/redshift/latest/mgmt/serverless-capacity.html), [Serverless billing](https://docs.aws.amazon.com/redshift/latest/mgmt/serverless-billing.html), [Serverless queues](https://docs.aws.amazon.com/redshift/latest/mgmt/serverless-workgroup-query-queues.html), [resize](https://docs.aws.amazon.com/redshift/latest/mgmt/resizing-cluster.html), [node types](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html), [usage limits](https://docs.aws.amazon.com/redshift/latest/mgmt/rs-mgmt-set-limit-cluster.html).

Prices, limits of RPU and node types change. Look again before you plan money with them.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
