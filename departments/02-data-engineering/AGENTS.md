# Rules for data work

## Who does what

| Need | Agent |
|---|---|
| Split a data job | `data-lead` |
| Tables, keys, history | `data-modeler` |
| Batch and streaming jobs | `pipeline-builder` |
| Slow or costly queries | `sql-tuner` |
| Strange or missing numbers | `data-quality-checker` |

## Normal order

`data-model` -> `build-pipeline` -> `data-quality` -> `sql-tuning` (only if slow)

## Rules

1. Write "one row is one ..." before you create a table.
2. Running a job twice must not change the result.
3. Raw data is never changed.
4. Rows in = rows out + rows rejected.
5. The date is an input, never "now".
6. Money has a currency and an exact type. Times have a time zone.
7. Never change or delete production data without a backup and the owner's approval.
8. Personal data stays out of logs, tests and prompts.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
