# Patterns

## How does it get in?

| | When | How |
|---|---|---|
| Completely new | Small, or cheap enough | Side table, check, exchange |
| By piece (day, month) | Events | Replace the complete piece |
| Merge by key | Things that change | `MERGE`, with a rule which version wins |
| Append | Raw layer only | With the number of the load. Doubles are taken out in the next layer |

**Merge**: the source must contain each key only once, otherwise chance decides:

```sql
MERGE INTO customers AS t
USING (
  SELECT * FROM (
    SELECT s.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, load_id DESC) AS n
    FROM staged_customers s) x WHERE n = 1) AS s
ON t.customer_id = s.customer_id
WHEN MATCHED AND s.updated_at > t.updated_at THEN UPDATE SET name = s.name, updated_at = s.updated_at
WHEN NOT MATCHED THEN INSERT (customer_id, name, updated_at) VALUES (s.customer_id, s.name, s.updated_at);
```

`s.updated_at > t.updated_at`: an old file that is played in again does not cover new data.

## Publish in one step

| | |
|---|---|
| Transaction | Small to middle |
| Rename or swap tables | Warehouse: `ALTER TABLE ... SWAP WITH`, `CREATE OR REPLACE` |
| View that points to the newest checked state | Going back is a line |
| Table formats with versions | Snapshot, and back to the one before |

## Order

A graph without circles. Each step names what it needs. Begin when the data are **there**, and not "at 4:00, by then it is surely ready". Steps that can fail alone stand alone. Nobody reads the result of a step that has not passed its checks.

## Time

Use the time of the **event** for numbers, the time of arrival for watching. Everything in UTC, the day of the business is calculated once, at one place: `business_date`. In the night of the clock change, a day has 23 or 25 hours.

## Size

| | Take |
|---|---|
| Some GB | SQL in the database or warehouse. DuckDB, Polars on one machine |
| Hundreds of GB | Warehouse |
| Very much, or not SQL | Spark |

Smaller is nearly always enough. A file of 4 GB needs no cluster.

## Settings

Everything that differs between test and production comes from outside. Each run writes one line: run id, date, code version, rows in, out, refused, time, state. This table answers most questions at night.

## ETL or ELT?

Load first, change afterwards in the warehouse: today the normal case. Changing **before** only for: personal data that may not get in, or volume that one does not want to pay for.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
