# Loops

A loop repeats work until a check passes. It always has a limit.

| Loop | Repeats until | Start it |
|---|---|---|
| [Story](story.md) | every task is finished | `factory run story` |
| [Metric](metric.md) | a number reaches its target | `factory run metric --metric "..."` |
| [Fix](fix.md) | the checks are green | `factory run fix` |
| [Review](review.md) | an independent review passes | `factory run review` |
| [Upkeep](upkeep.md) | the cleanup list is empty | `factory run upkeep` |

## Every loop follows the same rules

1. **A check decides,** not the agent.
2. **Each round starts fresh.** The state is in files and git, not in a long conversation.
3. **It works in a separate copy** on its own branch. You decide what to accept.
4. **It stops** at the round limit, the time limit, or the same problem three times.
5. **It cannot cheat.** Deleted tests, skipped tests and secrets are refused.

`factory` means `python .factory/factory.py` in your project.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
