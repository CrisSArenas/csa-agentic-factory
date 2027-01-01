# Crew

A lead divides a large job between specialists, watches them, and changes the plan when reality changes.

```
                 factory-manager
        +------------+------------+
   planner       builders      reviewers
                     |
                 integrator
```

## Use it when

- The job is long and needs different skills.
- The plan will change on the way.

## How to run it

1. The manager agrees on goal, budget and limits with the owner.
2. The `planner` agent makes the tasks. They go on the board.
3. The manager starts the tasks that are ready, three at most in the beginning.
4. Specialists work only on their own task and files, and return a proof.
5. The `tracker` agent reports regularly what is stuck or strange.
6. The manager changes the plan after each result: add, drop, reorder.
7. The `integrator` agent joins the work. Reviewers look at the joined result.
8. At the limit of the budget, stop and report, even if it is not finished.

## Roles

| Role | May do | May not do |
|---|---|---|
| Manager | Start agents, change the plan | Approve its own work |
| Specialist | Change its own files | Start other agents |
| Reviewer | Read and judge | Change code |
| Owner | Approve, stop, change the goal | - |

## Watch out

- A manager that starts to build loses sight of everything else.
- Reports without proof.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
