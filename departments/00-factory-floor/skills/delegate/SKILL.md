---
name: delegate
description: "Gives a task to another agent with the right amount of context and checks what comes back. Use whenever you start a helper agent."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Delegate

## When to use

- A task is separate, clear and has its own check.
- You want a fresh opinion that is not influenced by yours.
- Do not delegate something you can finish in a few steps yourself.

## Steps

1. Pick the agent whose job fits. See its department's `AGENTS.md`.
2. Write the brief in the format below. The helper knows nothing except what you write.
3. Point to files instead of pasting them.
4. Say what you already ruled out, so it does not repeat it.
5. For a review, give the work and the goal. Do not give your own opinion, or you will get it back.
6. When it returns, check the result yourself: run the command, open the file.
7. If it is wrong, send one clear correction. If it is wrong again, change the brief or do it yourself.

## Brief

```
Task:      one sentence
Goal:      why it matters
Read:      files and docs to start with
Change:    files it may change, or "nothing, only report"
Ruled out: what was already tried
Done when: the command or fact that proves it
Return:    what to send back, and how long it may be
```

## Done when

- The result was checked with your own eyes or command.
- The board shows the task as done or stuck.

## Common mistakes

- "Look at the code and improve it." No goal, no limit, no check.
- Repeating a helper's claim as a fact.
- Doing the same work yourself while the helper is doing it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
