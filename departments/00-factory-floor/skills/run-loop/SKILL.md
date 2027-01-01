---
name: run-loop
description: "Chooses and runs a loop that repeats work until a check passes, with limits so it always stops. Use for repeated work with a clear finish, such as failing tests, a list of stories or a number to improve."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Run loop

## When to use

- The work repeats, and a command can tell good from bad.
- If only a person can judge the result, do not loop. Work in short rounds with them.

## Steps

1. Name the check. No check, no loop.
2. Run the check once by hand. It must be able to fail and to pass.
3. Pick the loop from the table.
4. Set the limits: rounds and minutes. Start small, with 3 to 5 rounds.
5. Start it. The tool works in a separate copy of your code, on its own branch.
6. Watch the first round. Most bad loops are visible in round one.
7. Read the result, then accept or throw away the branch.

## Loops

| Loop | Repeats until | Command |
|---|---|---|
| Story | every task passes | `factory run story` |
| Fix | the checks are green | `factory run fix --rounds 5` |
| Review | an independent review passes | `factory run review --base main` |
| Metric | a number reaches its target | `factory run metric --metric "node size.js" --better lower --target 200` |
| Upkeep | tasks tagged `upkeep` are finished | `factory run upkeep` |

All of them stop on the round limit, the time limit, or the same problem three times.

## Done when

- The loop stopped for a reason you can name.
- You looked at the final changes, not only at the green check.

## Common mistakes

- A check that the agent can change. Protect it.
- Raising the limits when a loop is stuck. Change the approach.
- Leaving a long loop alone on a machine with secrets and no sandbox. See the `sandbox-setup` skill.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
