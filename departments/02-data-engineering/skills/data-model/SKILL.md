---
name: data-model
description: "Designs tables that answer real questions: one sentence for what a row is, things and events, keys that are proven, history, shared numbers and plain names, for analytics, warehouses and applications. Use for new tables, a star schema, slowly changing data, when reports show different numbers for the same word, when joins multiply rows, or before copying a source system into a warehouse."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Data model

Most wrong numbers in companies come not from wrong data, but from a table about which nobody can say what **one row** is. Then somebody joins it, rows multiply, and the sum is 8% too high. Nobody notices it for months. So each table begins with one sentence: "One row is one ...". If you need the word "or", it is two tables.

## When to use

- New tables, or a large change
- Two reports, one word, two numbers
- After a join there are more rows than before
- What about the past: old address, old price?
- A source system shall simply be copied

For a platform in depth: `snowflake-design`, `bigquery-design`, `databricks-lakehouse`, `mongodb-design`. Changing a used table: `schema-change`.

## Safety first

Designing and asking by reading is free. New tables in production, and everything with personal data, need a yes. Ask for each personal column: do we need it?

## Steps

### 1. Five questions

Real ones, from people who decide something with the answer. "Which customers bought in May for the first time?" They decide about the model. Not the source system.

### 2. Things and events

| | Example | Grows |
|---|---|---|
| Things | Customer, article, store | Slowly, change |
| Events | Order line, payment, login | Fast, never change |

### 3. One sentence each

"One row is one line of an order." Write it into the description of the table.

### 4. Key, and proof

Which columns make a row unique? Prove it with a query, on real data:

```sql
SELECT order_id, line_no, COUNT(*) FROM order_lines
GROUP BY order_id, line_no HAVING COUNT(*) > 1 OR order_id IS NULL;   -- must be empty
```

Own technical keys, if the natural one can change or comes from several systems.

### 5. What about the past?

For each column of a thing: does somebody ask for the **value of back then**? Three ways in [history](references/history.md).

### 6. Shared numbers

"Revenue", "active", "new": defined once, in one place, with a name for who decides. Everybody takes it from there.

### 7. Names

`ordered_at` (time), `ordered_on` (day), `amount_cents`, `currency`, `is_active`, `customer_id`. Same thing, same name, everywhere. Unit in the name.

### 8. Kinds

Money as a whole number or exact decimal. Times with zone, UTC. Empty means "unknown", and nothing else. Not `''`, not `-1`, not `1900-01-01`.

### 9. Write the five queries

Against the design, with a few invented rows. If they are long: change the model, and not the queries.

### 10. Try to break it

Customer without an order. Refund. Two addresses. Order changed afterwards. Same customer in two systems. Article deleted.

## Done when

- Each table has its sentence, a **proven** key, an owner
- The five questions are short queries
- "Revenue" has one place
- The strange cases were gone through

## Common mistakes

- Copying the tables of the source, and calling it a model.
- One wide table with lines for orders and payments.
- `SELECT DISTINCT`, so that the numbers fit.
- History for everything, or for nothing.
- Times without a zone, amounts without a currency.

## Files

| Open | When |
|---|---|
| [references/star.md](references/star.md) | Facts, dimensions, grain, joins that multiply |
| [references/history.md](references/history.md) | Values of today, of back then, of all times |
| [references/failures.md](references/failures.md) | Numbers that do not fit, and why |
| [references/example.md](references/example.md) | "Revenue in May": three reports, three numbers |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
