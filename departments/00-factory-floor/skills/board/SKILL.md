---
name: board
description: "Keeps the list of tasks, owners, blockers and results in simple files so any agent can see and continue the work. Use for any job with more than two tasks or more than one session."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Board

## When to use

- Work is shared between agents or sessions.
- You want to know who is doing what.

## Steps

1. Look at the board before doing anything: `python .factory/factory.py board`.
2. Add each task with an owner and a check.
3. Claim a task before you work on it. One agent holds one task.
4. Found extra work? Add it as a new task. Do not grow the current one.
5. Finish with `done`. The tool runs the check, and only then is it done.
6. If you cannot continue, use `stuck` and say why. A stuck task is useful information.

## Commands

```
factory board                                     show everything
factory board add "Save photo" --agent backend-builder --check "npm test" --files "src/upload/**"
factory board add "Show photo" --agent frontend-builder --needs T-01 --check "npm test"
factory board next --by builder-1                 claim the next ready task
factory board done T-01                           run the check and finish
factory board stuck T-02 --why "API key missing"
factory board decide "Use Postgres" --why "Team knows it"
```
Here `factory` means `python .factory/factory.py`. If the tool is not installed, keep a `BOARD.md` with the columns task, owner, status, needs, files and check, and follow the same rules by hand.

## Done when

- Every piece of work in progress is on the board.
- Each finished task has a passed check or a written proof.
- A new session can continue from the board alone.

## Common mistakes

- Working first and updating the board later.
- Tasks with no check.
- Reopening a finished task for a new idea. Add a new one.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
