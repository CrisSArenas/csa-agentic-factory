# Upkeep loop

Does the small jobs that nobody has time for.

## Use it when

- Old docs, unused code, outdated packages and small warnings are collecting
- You have a fixed time each week in which an agent may work

## Run it

```
factory board add "Remove unused exports in src/utils" --agent simplifier --tag upkeep --check "npm test"
factory board add "Repair the README quick start" --agent docs-writer --tag upkeep --check "npm run test:docs"
factory run upkeep --minutes 30
```

Only tasks with the tag `upkeep` are touched.

## Ideas for the list

| Job | Agent | Check |
|---|---|---|
| Docs that no longer match | `docs-writer` | The commands in them run |
| Code that nobody uses | `simplifier` | All tests, and a search by name |
| Packages with known problems | `dependency-auditor` to find, `backend-builder` to update | Tests, and a clean installation |
| Slow or random tests | `test-engineer` | Ten runs in a row are green |
| Warnings in the build | `backend-builder` | The number is smaller than before |
| Security promises whose proof is old | `defense-lead` | `acceptance_check.py` is green |

## It stops when

The list is empty, the time is up, or a task is stuck.

## A rhythm that works

| When | What | Minutes for you |
|---|---|---|
| Monday | Add what annoyed you last week, one line each | 5 |
| At night, once a week | The loop runs, with a limit | 0 |
| The next morning | Read the changes, merge or throw away | 15 |
| Once a month | Drop tasks that nobody misses | 5 |

Start it with the scheduler you already have, in a closed environment: see `sandbox-setup`.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| Twenty branches wait for you | More is made than you can read | Fewer tasks. Your reading time is the limit |
| Something "unused" was needed | Used by name, or from outside | Ask the owner for anything that others can call |
| An update breaks the app on Friday | No test for this part | Updates at the beginning of the week, one at a time |
| Changes nobody wanted | The list came from a tool, not from people | Only what annoys someone gets onto the list |

## Good to know

- One job for each task, so that every change is easy to review.
- Nothing here may touch login, payment or data without a person.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
