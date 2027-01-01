---
name: schema-change
description: "Changes database tables without downtime or lost data, in steps that can be undone. Use when adding, renaming, splitting or removing columns or tables that are in use."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Schema change

## When to use

- A table is used by a running app, a pipeline or a report.

## Steps

1. Find everyone who reads or writes it: code, jobs, reports, exports.
2. Take or confirm a backup, and know how to restore it.
3. **Add** the new column or table. Old code must keep working.
4. **Write both**, the old and the new.
5. **Copy** the old data in small batches. See the `backfill` skill.
6. **Compare** old and new until they match.
7. **Move the readers** one by one.
8. **Wait** at least one full business cycle, then remove the old one.

## Careful with

| Change | Risk |
|---|---|
| Rename | Breaks every reader at once. Add and move instead |
| New required column | Fails for old rows and old code |
| Changing a type | Can lock the table, or cut values |
| Adding an index | Can block writes. Use the online option of your database |
| Dropping | Cannot be undone without a backup |

## Done when

- Each step was released alone and could be undone.
- Nobody reads the old one anymore, and you have proof.

## Common mistakes

- Changing the table and the code in one release.
- Testing on an empty table.
- Dropping a column because a search in one repository found nothing.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
