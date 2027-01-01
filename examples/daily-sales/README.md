# Example: daily sales

A small data job that shows the most important rules of the [data engineering](../../departments/02-data-engineering/README.md) department.

```
sales.csv -> check each row -> daily_sales (one row is one store on one day)
                   |
                   +-> rejected (the bad row and the reason)
```

## Run it

```
python examples/daily-sales/pipeline.py 2026-05-01
python examples/daily-sales/test_pipeline.py
```

## What to notice

| Rule | In the code |
|---|---|
| The date is an input, never "now" | `load(db, rows, day)` |
| A second run changes nothing | It deletes and writes that day in one transaction |
| Bad rows are kept with a reason | The table `rejected` |
| Rows in = rows used + rows rejected | Checked before saving |
| Money is exact | Whole cents, never decimals |
| An empty day is an error | It stops instead of publishing zero |

`sales.csv` has problems on purpose: a repeated order, a negative amount and a missing store.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
