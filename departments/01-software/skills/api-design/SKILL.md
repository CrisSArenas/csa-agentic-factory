---
name: api-design
description: "Designs interfaces that others depend on: calls from the user's view, rights, errors, repeats, lists, versions and changes that break nobody, for REST, GraphQL, gRPC, events, webhooks and libraries. Use before building or changing an API, for error formats, pagination, idempotency, versioning, breaking changes, a public or partner API, or when users of an API keep making the same mistake."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# API design

Code inside can be changed on any afternoon. An interface that others use, hardly ever again. Somebody will rely on everything that one can see: on the order, on a typing error, on an error text. So show **little**, and show it from the view of the one who uses it, and not as a picture of your tables.

## When to use

- Others will depend on it: team, partner, app, agent
- A change at something that exists
- Errors, lists, repeating, versions, rights
- Users keep doing the same thing wrong

Only inside of one program: a good function is enough. Tools for AI agents: `tool-design`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Designing, examples, trying with a replacement | Each change that could break somebody |
| | New fields with personal data |

Everything that goes out is read by somebody. Give only fields that are needed: never the complete record from the database.

## Steps

### 1. Write the calls, before the code

As the user would like to write them. Three real tasks from beginning to end:

```
POST /v1/orders            { "items": [{ "sku": "A12", "quantity": 2 }] }   -> 201 { "id": "ord_81", "state": "open" }
POST /v1/orders/ord_81/payment  { "card_token": "..." }                     -> 200 { "state": "paid" }
GET  /v1/orders?state=paid&limit=50                                         -> 200 { "data": [...], "next": "c_9f" }
```

Show it to somebody who will use it. What do they guess wrongly?

### 2. Names from their world

`order`, `invoice`. Not `tbl_ord_hdr`. The same thing has the same name everywhere. Forms: times in ISO with `Z`, money as whole cents with currency, ids as text with a beginning (`ord_81`).

### 3. For each call: a small table

Who may? What goes in, with limits? What comes out? What can go wrong? May one repeat it?

### 4. Rights to the record

Login says who. Each access by id asks in addition: does **this** belong to them? Otherwise: 404, as if it did not exist.

### 5. One form of error

```json
{ "error": { "code": "card_declined", "message": "The card was declined.", "field": "card_token", "request_id": "r_82h" } }
```

`code` is for programs and never changes. `message` is for people and may change. More in [details](references/details.md).

### 6. Sent twice

What creates or charges takes a key from the caller (`Idempotency-Key`). Same key: same answer, and only one order.

### 7. Limits

Each list has one, each body has one, each caller has one (429 with `Retry-After`).

### 8. Changing

Adding is fine. Removing, renaming, making stricter breaks somebody. Rules in [changes](references/changes.md).

### 9. Write it down in a form for machines

OpenAPI, or `.proto`, or the schema of GraphQL. Checked in the pipeline: does the program fit to it, and does this change break anybody?

### 10. Try it as a stranger

Somebody does the three tasks, only with the documentation. Watch. Say nothing. Where do they stop?

## Done when

- A stranger has done the three tasks without asking you
- For each call stands: who, limits, errors, repeat
- Access with the account of somebody else was tried, and refused
- A check in the pipeline stops breaking changes

## Common mistakes

- 200 with `"success": false` inside.
- Ids that count up, and everybody can count your customers.
- One call that does everything, with 14 switches.
- List without an end. Works until the first large customer.
- Error message with SQL and file path.
- `null`, `""`, missing: three things for one meaning.

## Files

| Open | When |
|---|---|
| [references/details.md](references/details.md) | Codes, lists, errors, webhooks, long work |
| [references/changes.md](references/changes.md) | Changing without breaking, versions, ending something |
| [references/failures.md](references/failures.md) | Users stumble, or suffer |
| [references/example.md](references/example.md) | An interface for partners, second try |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
