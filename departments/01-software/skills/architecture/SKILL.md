---
name: architecture
description: "Chooses a structure for a system that fits its real needs and keeps costly decisions visible. Use for a new app or service, or when the current structure slows everyone down."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Architecture

## When to use

- You are starting something new.
- A change is hard to undo: data store, service split, main framework.

## Steps

1. Write the needs with numbers: users, data size, speed, uptime, budget, team.
2. Draw the system as boxes and arrows, ten boxes at most.
3. For each piece of data, name one owner.
4. Start with one app and one database. Split only for a reason you can measure.
5. Put the parts that change often behind clear borders.
6. Walk through four bad days: a part is down, traffic is ten times higher, bad data comes in, someone attacks.
7. Write the decision with the `decision-log` skill.
8. Build one thin path through all the boxes first.

## Boring choices that are usually right

| Question | Start with |
|---|---|
| Database | One relational database |
| Services | One app with clear modules |
| Background work | A table or a simple queue |
| Cache | None, until a measurement asks for it |
| Login | A trusted provider or library, never your own crypto |

## Done when

- A new person understands the picture in five minutes.
- Every box has a reason to exist.
- The thin path runs.

## Common mistakes

- Choosing tools before knowing the needs.
- Many services for a small team.
- No plan for deleting, restoring or moving data.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
