# Working with many agents

## First: do you need them?

One agent is cheaper, simpler and often better. Use more for three reasons only:

1. **Speed:** there are tasks that do not touch each other.
2. **Independence:** someone who did not build it should judge it.
3. **Focus:** the job is too large for one session.

## Divide

- One task, one owner, one check.
- Agree on shared names, types and tables first.
- Give each task its own files with `--files`. The tool will not run two tasks that touch the same files at once.

## Track

```
TASK  AGENT             STATUS           ROUND  TIME  TITLE
T-01  backend-builder   done             1/5    -     Save the photo
T-02  frontend-builder  building         2/5    4m    Show the photo
T-03  test-engineer     waiting on T-02  0/5    -     Test the full flow
T-04  docs-writer       STUCK            5/5    -     Describe the upload

T-04 needs you: used all 5 rounds. Last problem: failed: npm run test:docs
```

- `factory board` shows now, `factory board log` shows what happened.
- `.factory/runs/` keeps each task text and each answer.

## Limit

| Limit | Where |
|---|---|
| Agents at once | `--agents` |
| Time for the run | `--minutes` |
| Tries for each task | `--rounds` when you add it |
| Money for each call | `max_budget_usd`, for Claude Code |

## When it goes wrong

| You see | Do |
|---|---|
| The same problem three times | Change the task, not the limit |
| Many conflicts when joining | Tasks share files. Divide them again |
| Everything passes, but it is bad | The checks are weak. Improve them first |
| Agents do extra work | Add `--files`, and write what is not included |

More: [ORCHESTRATION.md](../ORCHESTRATION.md)

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
