---
name: context-budget
description: "Keeps an agent's context small and relevant so that it stays sharp and cheap. Use when sessions get long, slow or forgetful, or when many skills and tools are installed."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Context budget

## When to use

- The agent forgets rules, repeats itself or mixes up files.
- Cost per task is growing.

## Steps

1. Look at what is always loaded: rule files, skill descriptions, tool lists.
2. Remove what was not used in the last ten tasks.
3. Shorten `AGENTS.md` to what an agent cannot find out by itself.
4. Send long outputs to a file, and read only the lines you need.
5. Give searches and wide reading to a helper that returns a summary.
6. Start a new session for a new task. Use the `handoff` skill.
7. Measure again: does the work still succeed with less?

## What to do when it gets full

| Situation | Do |
|---|---|
| New, unrelated task | New session |
| Same task, lots of noise | Handoff note, new session |
| Side question | Helper agent |
| In the middle of a hard bug | Continue, then hand off |

## Done when

- The always-loaded part is known and small.
- Long outputs no longer enter the conversation.

## Common mistakes

- Pasting whole logs.
- Installing every skill you find.
- Summarizing so much that the important detail is lost.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
