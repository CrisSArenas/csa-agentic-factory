---
name: divide-work
description: "Splits a job between agents so that they never block or overwrite each other. Use when several tasks could run at the same time."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Divide work

## When to use

- There are at least three tasks that could be separate.
- One agent alone would take too long, or needs very different skills.

## Steps

1. List the tasks with the files each one will change.
2. Draw what needs what. Tasks with nothing before them can start now.
3. Find shared files. Either give the shared file to one owner, make that change first, or run those tasks one after the other.
4. Agree on the shared parts first: names, types, table columns, API shapes. Write them down before anyone builds.
5. Choose the owner by skill, and the number of agents by how many tasks are truly separate.
6. Plan who joins the work, and in which order.
7. Put everything on the board.

## Is it worth splitting?

| Situation | Agents |
|---|---|
| Tasks share most files | 1 |
| Two or three separate areas | 2 or 3 |
| Many equal, separate items | A swarm, 3 to 5 at once |
| The design is still unclear | 1, until it is clear |

More agents cost more, and somebody has to join their work. If joining takes longer than building, use fewer.

## Done when

- Every task has one owner and its own files.
- The shared parts are written down and agreed.
- The order of joining is known.

## Common mistakes

- Starting builders before the shared parts are agreed.
- Giving two agents "different parts" of the same file.
- Splitting just because it is possible.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
