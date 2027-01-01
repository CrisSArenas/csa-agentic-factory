# Agreeing before building

What crosses the seam is written down, small and exact. Then each side can work alone, and both fit at the end.

## What belongs into it?

| | Example |
|---|---|
| Names | It is called `invoice`, everywhere. Not `bill`, not `receipt` |
| Form of the data | Types, with an example that is filled in |
| What can be missing | `cancelled_at` may be `null`. `total` never |
| Units | Cents, UTC, ISO country codes |
| Errors | `404 {"error": "not_found"}`, for strangers too |
| Who may | Table of roles |
| Behavior | Same request twice: the same result |

Not: how somebody does it inside.

## An example

```ts
// contracts/invoice.ts      owner: manager. Changes only by agreement.
export type Invoice = {
  id: string;                    // "inv_417"
  orderId: string;
  kind: "invoice" | "cancellation";
  totalCents: number;            // whole number, can be negative for a cancellation
  currency: "EUR" | "USD";
  issuedAt: string;              // ISO, UTC
  file: "ready" | "pending";
};
// GET /api/orders/:orderId/invoice -> 200 Invoice | 404 {"error":"not_found"}
// Order of somebody else: 404 too.
```

And beside it two or three **filled** examples as files: normal, pending, cancellation. The page is built with them, and the server is tested against them. So both sides use the same truth.

## Kinds of seams

| Between | Agreement |
|---|---|
| Page and server | Types and examples, or OpenAPI |
| Two services | Events with a schema, who sends, twice is allowed |
| Pipeline and report | Table: columns, types, key, when ready, what "empty" means |
| Agents that write texts | Outline, terms, tone, length, who writes which chapter |
| Agents that search | Question of each one, what they must **not** cover, form of the answer |

## Changing it

It will be wrong somewhere. Then:

1. Stop, and say it at once to the manager
2. Who is hit? All of them hear it, with the new version
3. Better add than change: a new field hurts nobody
4. A line into the decision log

Never: one side changes it silently, "only a small thing".

## Trying it, before all begin

Ten minutes: take a filled example, and go through it from both sides. "I get this. Do I have everything to draw the page?" Mostly, one thing is missing. Now it costs a sentence. At the end, it costs a day.

## How strict?

| Situation | Agreement |
|---|---|
| Two helpers, one afternoon | A file with types and two examples |
| A team, some weeks | The same, plus a test that checks both sides in the pipeline |
| Another company | Written, with versions, and a time until old versions end |

The further away the other side is, the more must be written, because asking costs more.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
