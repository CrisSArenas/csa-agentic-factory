# Usual causes with their repairs

## Server and database

| You see | Cause | Repair |
|---|---|---|
| Many equal queries for one page | Query inside a loop | Fetch all in one query |
| One query slow, many rows read, few given back | Missing index, or a filter that cannot use one | See `sql-tuning` |
| Time passes, the processor does nothing | Waiting for an outside service | Side by side, later, or saved |
| Slow only with many users | Too few connections, a lock, one single queue | Shorten what is held, then enlarge the pool |
| Slow after each new version | Cold start | Load before it gets users |
| Large answers | Everything is sent | Only the needed fields, in pages |

Query in a loop, the classic:

```python
# 1 + 200 queries
for order in orders:
    order.customer = db.customer(order.customer_id)

# 2 queries
ids = {o.customer_id for o in orders}
customers = {c.id: c for c in db.customers(ids)}
for order in orders:
    order.customer = customers[order.customer_id]
```

## Pages

| You see | Repair |
|---|---|
| Huge pictures | Right size, modern format, load the ones further down later |
| Much script for a little page | Load parts only when they are needed, smaller packages |
| One request waits for the other | Start at the same time, or combine on the server |
| Everything jumps | Reserve space for pictures and ads |
| Typing feels sticky | Long work in pieces, or away from the main thread |
| Long list | Only draw what can be seen |

## Programs and jobs

| You see | Repair |
|---|---|
| Searching a list inside a loop | A set or a dictionary |
| Everything in memory | Read and write in pieces |
| Row by row into the database | In groups of some thousands |
| Processes everything each night | Only what is new or changed |
| One after another, and independent | Side by side, with an upper limit |

## Builds and tests

Save downloads, run jobs side by side, build only what has changed, no fixed waiting. See `ci-setup` and `test-audit`.

## Before you save results (cache)

A cache exchanges correctness for speed. Answer these five questions first:

1. How old may the answer be? Who decided that?
2. What belongs in the key? User, language, rights, version. Forgotten means: wrong data for somebody.
3. When does it become invalid? Time alone is the simplest way.
4. What happens when it is empty, and 1,000 requests come at the same time?
5. Is it fast enough without a cache? If so, leave it.

Never save personal answers in a shared place. In doubt `Cache-Control: no-store`.

## What seldom helps

- Other ways of writing a loop, when a network call stands beside it
- Another language for a program that waits
- A larger machine for a query in a loop
- "Asynchronous" for work that keeps the processor busy

## How much to expect

| Kind of change | Usual gain |
|---|---|
| Remove needless work | Large |
| Right index, queries combined | Large |
| Side by side | As many times as there are independent parts, at most |
| Larger machine | Small to medium, each month again on the bill |
| Nicer loops | Small |

These are rough experiences for ordering the ideas, and no promises. Your measurement decides.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
