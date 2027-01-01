# Upkeep loop

Does the small jobs that nobody has time for.

## Use it when

- Old docs, unused code, outdated packages and small warnings are collecting.

## Run it

```
factory board add "Remove unused exports in src/utils" --agent simplifier --tag upkeep --check "npm test"
factory board add "Repair the README quick start" --agent docs-writer --tag upkeep --check "npm run test:docs"
factory run upkeep --minutes 30
```

Only tasks with the tag `upkeep` are touched.

## Ideas for the list

| Job | Agent |
|---|---|
| Docs that no longer match | `docs-writer` |
| Code that nobody uses | `simplifier` |
| Packages with known problems | `dependency-auditor` to find, `backend-builder` to update |
| Slow or random tests | `test-engineer` |

## It stops when

The list is empty, the time is up, or a task is stuck.

## Good to know

- One job for each task, so that every change is easy to review.
- Start it at a fixed time each week with the scheduler you already use, in a closed environment.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
