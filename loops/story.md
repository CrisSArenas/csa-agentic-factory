# Story loop

Builds a list of small tasks, one after another. Each round uses a fresh agent.

## Use it when

- A feature is planned as small tasks, and each has a check.

## Run it

```
factory board add "Save the photo" --agent backend-builder --check "npm test upload"
factory board add "Show the photo" --agent frontend-builder --needs T-01 --check "npm test profile"
factory run story --minutes 45
```

## One round

1. Take the next ready task.
2. A fresh agent receives the task, its files and its check.
3. The tool runs the checks and a second agent reviews.
4. Passed: join it and take the next task. Not passed: give the reason to the next round.

## It stops when

Every task is done, the time is up, or a task is stuck. Other tasks continue when one is stuck.

## Good tasks

| Too big | Right size |
|---|---|
| "Build the profile page" | "Show name and photo on the profile page" |
| "Add login" | "Refuse a wrong password with a clear message" |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
