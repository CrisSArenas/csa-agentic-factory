---
name: api-design
description: "Designs an API that is easy to use correctly and hard to use wrongly. Use when creating or changing an HTTP API, a library interface or a contract between services."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# API design

## When to use

- Other people, teams or systems will depend on it.

## Steps

1. Write the calls as the user would like to write them, before any code.
2. Name things after the user's world, not after your tables.
3. Decide for each call: who may use it, what goes in, what comes out, what can go wrong.
4. Make wrong use impossible or loud. Check every input.
5. Plan for repeats. A call that creates or charges needs a key, so that sending it twice does it once.
6. Put a limit on every list, and a size limit on every body.
7. Use one error shape everywhere.
8. Decide how it may change later without breaking users.

## One error shape

```json
{ "error": { "code": "card_declined", "message": "The card was declined.", "field": "card", "request_id": "r_82h" } }
```
`code` is for programs and never changes. `message` is for people.

## Safe and unsafe changes

| Safe | Breaks users |
|---|---|
| Adding an optional input | Adding a required input |
| Adding a field to the answer | Removing or renaming a field |
| Accepting more | Accepting less |

## Done when

- Someone can use it from the docs without asking you.
- Every call has its permission, limits and errors written down.

## Common mistakes

- Showing internal ids, tables or error traces.
- Returning success with an error inside.
- Checking who the user is, but not if this thing belongs to them.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
