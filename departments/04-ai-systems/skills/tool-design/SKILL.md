---
name: tool-design
description: "Designs tools that agents call correctly and that stay safe when called wrongly. Use when giving an agent a new ability, or when it picks the wrong tool or wrong inputs."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Tool design

## When to use

- An agent must read or change something outside its text.

## Steps

1. Write three tasks the agent must finish with this tool.
2. Shape the tool around the task: `refund_order`, not `http_post`.
3. Write the description for a reader who knows nothing: what, when, when not, what comes back.
4. Use strict inputs. Fixed choices are better than free text.
5. Return only what is useful, with ids that the next tool accepts.
6. Write helpful errors: "No order 812. Use find_orders to search by email."
7. Check rights, limits and repeats inside the tool.
8. Give it to an agent without extra help, and watch.

## Risk levels

| Level | Example | Rule |
|---|---|---|
| Read | Search orders | Allowed, logged |
| Change, can be undone | Add a note | Allowed with limits |
| Change, cannot be undone | Send, pay, delete | A person approves |

## Done when

- An agent finishes the three tasks with no extra hints.
- Wrong calls get a useful error and do no harm.

## Common mistakes

- Two tools that sound the same.
- An error that only says "failed".
- A general "run any command" tool because it is quick to build.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
