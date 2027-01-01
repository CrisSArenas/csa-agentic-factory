---
name: run-factory
description: "Runs a team of agents on one goal, from planning to an approved result. Use when a job has several separate tasks and needs different specialists."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Run factory

## When to use

- The `divide-work` skill found at least three separate tasks.
- The goal and the checks are clear. If not, start with the `spec` skill.

## Steps

1. Take the role of the `factory-manager` agent. You stay in the main session.
2. Get the plan from the `planner` agent and put it on the board.
3. Show the owner the plan in a few lines. Wait for a yes if anything is costly or hard to undo.
4. Choose an orchestrator.
5. Start the ready tasks, three agents at most to begin with.
6. Each time one returns: run its check, update the board, start what is now ready.
7. Send high-risk tasks to a security review as well.
8. Join the work with the `integrator` agent and run all the checks again.
9. Report what is done, what is not, and what the owner must decide.

## Orchestrators

| Use | When |
|---|---|
| Pipeline | each step needs the one before |
| Panel | you want independent opinions on one thing |
| Arena | several solutions compete |
| Swarm | many separate tasks of the same kind |
| Crew | a long job with a lead and specialists |
| Factory line | tickets keep arriving: `factory run line --agents 3` |

## Done when

- Every task is done, dropped or stuck with a reason.
- All checks pass on the joined result.
- The owner has a short report with proof.

## Common mistakes

- Starting everything at once.
- Skipping the joined check because each part passed alone.
- Continuing for hours when the first two tasks already showed that the plan is wrong.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
