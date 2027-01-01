# Orchestration

How work is divided, run and tracked, so that many agents behave like one good team.

## The roles

```
owner            decides the goal and approves
  factory-manager   runs the job, starts agents, checks results
    planner           makes the tasks
    leads             split the work of their department
    specialists       build, test, audit
    reviewers         judge, and never change
    tracker           finds what is stuck
    integrator        joins the pieces
```

Only the manager starts agents. Leads and planners give back a plan, and the manager carries it out. So there is always one place that knows everything.

## The life of a task

```
open -> building -> checking -> reviewing -> done
              \         \           \
               +---------+-----------+--> again, with the reason
                                     +--> stuck, needs the owner
```

| Word | Meaning |
|---|---|
| open | Waiting for its needs, or ready |
| building | One agent has claimed it |
| checking | The tool runs the checks |
| reviewing | Another agent looks at it |
| done | Checked, reviewed and joined |
| stuck | Used its limit, or the same problem three times |

## Divide

1. Cut by result, not by layer. Each task ends with something you can run or see.
2. Write the shared parts first: names, types, tables, API shapes.
3. Give each task its own files.
4. A task fits in one fresh session.
5. The riskiest task comes first.

## Choose

| Question | Answer |
|---|---|
| Can one agent do it well? | One agent |
| Does each step need the last one? | [Pipeline](orchestrators/pipeline.md) |
| Do you need independent opinions? | [Panel](orchestrators/panel.md) |
| Are several solutions possible, and does it matter? | [Arena](orchestrators/arena.md) |
| Many separate tasks of one kind? | [Swarm](orchestrators/swarm.md) |
| A long job with many skills? | [Crew](orchestrators/crew.md) |
| Tickets that keep arriving? | [Factory line](orchestrators/factory-line.md) |

They can be combined. A crew can use an arena for one decision, and a swarm for one large step. Keep it to two levels.

## Hand over

What goes from one agent to the next is short and always has the same parts:

| Part | Example |
|---|---|
| Result | Done: customers can download an invoice |
| Changed | `src/invoices/download.ts` and its test |
| Proof | `npm test invoices`: 12 passed |
| Open | Very old invoices have no PDF |

Give a reviewer the work and the goal, never your opinion about it.

## Limits

| Limit | Start with |
|---|---|
| Agents at once | 3 |
| Tries for each task | 5 |
| Time for a run | 60 minutes |
| Same problem | 3 times, then stop |

Raise a limit only after a run that went well.

## Track

- The board is the truth. Use `factory board`.
- Each change is in the log: `factory board log`.
- Decisions have their reason: `factory board decide`.
- Each task text and answer is saved in `.factory/runs/`.

## Trust

An agent's report is a claim. Before you build on it:

1. Run the check yourself.
2. Look at the changed files.
3. Ask what was not done.

## What still needs a person

The goal, the budget, anything that cannot be undone, and the final yes.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
