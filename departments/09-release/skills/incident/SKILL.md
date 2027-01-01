---
name: incident
description: "Handles a live problem in the right order: limit damage, tell people, find the cause, prevent a repeat. Use when production is broken, data is wrong or there may be a security breach."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Incident

## When to use

- Users are affected now.

## Steps

1. **Name it.** What is broken, for whom, since when, how bad?
2. **One lead.** One person decides. Others help.
3. **Limit it.** Go back to the last good version or switch the feature off.
4. **Tell people.** Short, honest, with the time of the next message.
5. **Check.** Is the signal normal again?
6. **Keep the facts.** Logs, times, commands.
7. **Find the cause** with the `debugging` skill.
8. **Learn.** Write the report within a few days, and use the `learn` skill.

## Message

> Since 10:20, some customers cannot pay. We have gone back to the last version and payments work again. We are checking if any orders are missing. Next update at 11:30.

## If it is a security problem

Do not delete anything. Replace keys that may be known. Limit access. Call the person responsible for security and law, because some countries require a report within a short time.

## Done when

- The signal is normal, and users were told.
- The report has a timeline, a cause and a few improvements with owners.

## Common mistakes

- Looking for the cause while users still suffer.
- Silence.
- Asking who did it, instead of why it was possible.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
