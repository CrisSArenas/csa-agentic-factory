---
name: make-plan
description: "Turns a spec into small ordered tasks with an owner, files and a check for each. Use when the goal is clear and the work takes more than one step."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Make plan

## When to use

- There is a spec or a clear goal.
- The work is more than one sitting, or more than one agent.

## Steps

1. Read the code that will change. Plan from real files, never from memory.
2. Cut the work into thin slices. Each slice goes through all the layers it needs and can be shown working.
3. Put the biggest unknown first. A failed guess is cheap on day one.
4. Size each task so that one agent can finish it in one fresh session.
5. Give each task: owner, files, needs, check and risk.
6. For a change that touches many places: add the new way, move the callers in groups, then remove the old way.
7. Read the plan as the builder. Anything you would have to guess is missing.

## Example

| Task | Owner | Needs | Files | Check | Risk |
|---|---|---|---|---|---|
| Save an uploaded photo | backend-builder | - | `src/upload/**` | `npm test upload` | high |
| Show the photo on the profile | frontend-builder | T-01 | `src/profile/**` | `npm test profile` | normal |

## Done when

- Every check in the spec belongs to a task.
- No task needs another that comes later.
- Tasks that can run together do not share files.

## Common mistakes

- Splitting by layer. If week one is only tables and week two only server code, nobody can try anything until week three.
- Tasks such as "add tests". Tests belong to the task they prove.
- Planning every detail of step nine before step one is known to work.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
