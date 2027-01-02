# Loops

A loop repeats work until a check passes. It always has a limit.

| Loop | Repeats until | Start it |
|---|---|---|
| [Story](story.md) | every task is finished | `factory run story` |
| [Metric](metric.md) | a number reaches its target | `factory run metric --metric "..."` |
| [Fix](fix.md) | the checks are green | `factory run fix` |
| [Review](review.md) | an independent review passes | `factory run review` |
| [Upkeep](upkeep.md) | the cleanup list is empty | `factory run upkeep` |

`factory` means `python .factory/factory.py` in your project.

## Which one?

| You say | Loop |
|---|---|
| "Build these five small things" | Story |
| "Make it faster, smaller, cheaper, more often right" | Metric |
| "The build is red" | Fix |
| "It is finished. Look at it hard" | Review |
| "Tidy up while I do something else" | Upkeep |
| "Write a nicer text", "design a logo" | None. Only a person can judge it, so work in short rounds with them |

## Every loop follows the same rules

1. **A check decides,** not the agent.
2. **Each round starts fresh.** The state is in files and git, not in a long conversation.
3. **It works in a separate copy** on its own branch. You decide what to accept.
4. **It stops** at the round limit, the time limit, the budget, or the same problem three times.
5. **It cannot cheat easily.** Deleted tests, skipped tests, changed measuring files and secrets are refused.

## Before the first loop: five minutes

1. `python .factory/factory.py doctor` says "Ready"
2. Your check fails when something is broken. Try it: break a line, run the check, see it red
3. Your check passes now, or you know exactly why not
4. Your own work is committed
5. You have chosen limits. For a first try: three rounds, 20 minutes

## Afterwards: read, then accept

```
git diff HEAD...BRANCH-THE-LOOP-NAMES      what has changed
git merge BRANCH-THE-LOOP-NAMES            accept it
git branch -D BRANCH-THE-LOOP-NAMES        or throw it away
```

Look first at the tests that were changed, then at files you did not expect, and then at the rest.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
