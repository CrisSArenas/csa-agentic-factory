---
name: docs-sync
description: "Finds docs that no longer match the product and repairs them. Use after a release, after changes to commands or settings, or when new users get stuck."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Docs sync

## When to use

- Behavior, commands, settings or screens changed.

## Steps

1. List what changed since the last check.
2. Search the docs for each changed name, command and setting.
3. Run the commands in the quick start on a clean copy.
4. Repair in this order: wrong, missing, unclear.
5. Delete pages about things that no longer exist.
6. Check links and examples.
7. Let an automatic check run the important examples, if you can.

## Order of importance

| Page | Why |
|---|---|
| README and quick start | Everyone reads them |
| `AGENTS.md` | Agents follow it word for word |
| Settings and commands | People copy from them |
| Background | Few read it, but it lives long |

## Done when

- A new person reaches the first success with the docs only.
- No page describes something that is gone.

## Common mistakes

- Writing about the change, and not about how it works now.
- Repeating the same fact on five pages. Keep one and link to it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
