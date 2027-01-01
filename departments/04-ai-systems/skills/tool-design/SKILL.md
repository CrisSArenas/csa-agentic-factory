---
name: tool-design
description: "Designs tools that models use correctly: shaped around the job, clear names and descriptions with when-not, strict inputs, short useful results with ids, errors that say what to do next, and checks for rights, limits and repeats inside. Use when writing tools or functions for an agent, when the agent picks the wrong tool, sends wrong parameters or floods its context, or before giving an agent an action that changes something."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Tool design

For a model, the tool is the world. It does not see your code, only a name, a few lines and what comes back. If it uses a tool wrongly, mostly a new colleague would do the same with this text. So a good tool is no copy of an interface. It is a small, honest **offer**: does one thing that somebody really wants to have done, says briefly what came out, and explains a mistake in a way that the next try succeeds.

## When to use

- New tools for an agent
- It takes the wrong one, or wrong parameters
- Results fill the window
- Before the first tool that changes something

As a server for several programs: `mcp-server`. Which rights: `permission-audit`. Interfaces for programs: `api-design`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading tools against test data | Each tool that sends, pays, deletes, changes rights |
| | Access to data of persons |

The tool checks. Always, and as if the call came from the internet. A sentence in the description protects nothing.

## Steps

### 1. Three jobs

What shall the agent finish with it? From this, and not from the interface, comes the form.

### 2. One thing that somebody wants

`find_late_orders(days)`, and not `GET /orders` plus filter plus 14 pages. Do three calls always come together? One tool. But not a swiss knife with `action="..."`.

### 3. Name

Verb and thing: `search_orders`, `refund_order_line`. Two tools that sound alike: join or rename. With many: common beginning, `crm_...`.

### 4. Description

For a clever stranger: what it does, when to take it, when **not**, what comes back, what it costs or changes. [Descriptions](references/descriptions.md).

### 5. Inputs

Few. Lists of allowed values instead of free text. Limits. Ids instead of names. No parameter that the program knows itself (user, right): **never** ask the model for it.

### 6. Result

What does it need for the next step? Only that. Words instead of codes, ids for going on, "12 of 340 shown, narrower with `since`". Below about 1,000 tokens as a rule.

### 7. Errors

What is wrong, and what now: "No order 812. Numbers have 5 digits. Search by mail: `search_orders(email=...)`."

### 8. Inside

Form, right of the **user**, limit, state, twice. And a time limit. [Inside](references/inside.md).

### 9. Levels

Reading, changing, cannot be taken back: three kinds of tools, never mixed in one.

### 10. Watch

Give it to an agent with the three jobs, without help. Read. Change names and texts, and try again. Then into the cases.

## Done when

- Three jobs are finished without additional explanations
- Wrong calls do no harm, and the next one is right
- Somebody else's data cannot be reached, tried
- The largest result is known and limited

## Common mistakes

- Each address of the interface becomes a tool. 60 pieces.
- `run_query(sql)`, because it is quick.
- Result: 9,000 tokens of raw JSON.
- "Error 400".
- `user_id` as a parameter.

## Files

| Open | When |
|---|---|
| [references/descriptions.md](references/descriptions.md) | Names, texts, parameters, results |
| [references/inside.md](references/inside.md) | Rights, limits, twice, approval, code |
| [references/failures.md](references/failures.md) | Wrong tool, wrong values, flood |
| [references/example.md](references/example.md) | 31 tools become 6 |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
