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

## Your own time is the limit

Five agents build more in an hour than one person can read in a day. Work that no one has read is not finished, it is only waiting. So:

- Begin with one agent, and add the second when you are bored
- Small tasks, because a small change can be read in five minutes
- Automatic checks for everything that a machine can judge
- Read tests first, then files that you did not expect, then the rest
- Two open jobs are better than six that are nearly done

## A first evening with three agents

```
python .factory/factory.py doctor
python .factory/factory.py run goal "Members can add a photo to their profile"
python .factory/factory.py board
python .factory/factory.py run goal --yes --agents 3 --minutes 45 --budget 8
```

The second command plans and stops. Read the tasks: does each have a check, and do they share files? Then the last one builds. In the morning read `report.md` in `.factory/runs/`, and the change itself.

More: [ORCHESTRATION.md](../ORCHESTRATION.md), with starting texts in each [orchestrator](../orchestrators/README.md) guide.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
