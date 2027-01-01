# Who uses it?

"Nobody" is a claim. Collect proof from three directions.

## 1. Text

In **all** repositories of the company, not only in yours:

```
gh search code "customer_address" --owner your-company
```

Also in other forms: `customerAddress`, `CustomerAddress`, `customer-address`, in settings, templates of mails, tests, notebooks, dashboards, files of the reporting tool. Put together from pieces (`prefix + "_address"`) is not found by any search.

## 2. The database itself

| | |
|---|---|
| PostgreSQL | `pg_stat_statements` contains the queries of some weeks. Views and functions: `pg_depend`, `information_schema.view_column_usage` |
| MySQL | `performance_schema.events_statements_summary_by_digest` |
| Snowflake | `ACCESS_HISTORY`, down to columns |
| BigQuery | `INFORMATION_SCHEMA.JOBS`: `referenced_tables`, text of the query |
| Databricks | System tables for lineage |

Look at **which users**: each tool should have its own. "app" for everything tells nothing. Look over a complete cycle: month end, quarter, yearly report.

## 3. People

Ask in the channel where everybody is: "On 1 June, `customers.address` goes away. New: `addresses`. Who uses it?" With a date. Two weeks. Then once more.

## Then the gentle test

Before deleting, make it unusable in a way that can be taken back in a second:

| | |
|---|---|
| Rename | `address` -> `address_to_delete_2026_07` |
| Take away rights | For one user after the other |
| View in between | Readers use a view. Below it you can change what you like |
| Switch off for an hour | Announced, at a good time of day, when everybody is there |

Somebody shouts? Back within a second, and you have found a reader.

## Often forgotten

- Copies and change data capture into the warehouse: **they** break first
- `SELECT *` and `INSERT INTO t VALUES (...)` without names of columns
- Exports to partners, each quarter
- Old version of the phone app, still on 8% of phones
- Jobs that run once a year
- Backups: restoring an old one into the new form
- Test data and example files
- A colleague with Excel

## Write it down

```
customers.address
  shop-api         writes, reads    moves in release 412
  invoice-job      reads            moves in release 412
  warehouse CDC    copies           data team, 14 May
  Excel of sales   reads            gets a view, until 30 June
  last seen in the log: 3 June, user "invoice_job"
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
