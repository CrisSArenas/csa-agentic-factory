---
name: agent-memory
description: "Gives an agent the right facts at the right time, and forgets the rest. Use when an agent loses track in long tasks or repeats mistakes between sessions."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Agent memory

## When to use

- You have real examples where a missing fact caused a failure.

## Steps

1. Collect those failures, and write the fact that was missing.
2. Choose the type from the table.
3. Write each memory as one short fact with date and source.
4. Load only a small index every time. Load details when they are needed.
5. Before saving, look for an old memory to update or delete.
6. Never save secrets. Save personal data only with a reason and an end date.
7. Mark facts that came from outside as not verified.
8. Clean up regularly. Check old facts against reality before using them.

## Types

| Type | Lives | Place |
|---|---|---|
| Notes for this task | Until the task ends | A file in the run folder |
| State of the work | Until it is merged | The board |
| Project facts | Until they change | `AGENTS.md` or the wiki |
| User wishes | Until the user changes them | A file the user can read and edit |

## Done when

- The old failures no longer happen.
- The user can see, change and delete what is remembered.

## Common mistakes

- Saving whole conversations.
- Believing an old memory more than the current code.
- Letting a web page write into long-term memory. An attack would stay there.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
