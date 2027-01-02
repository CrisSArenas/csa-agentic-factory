# 00 Factory floor

The office of the factory. It understands the goal, plans the work, divides it, tracks it and brings back one result.

**Start here.** If you install only one department, install this one.

| You want to | Use |
|---|---|
| Begin anything | the `start` skill |
| Make a vague idea clear | `interview`, then `spec` |
| Split work between agents | `make-plan`, then `divide-work` |
| See who is doing what | `board` |
| Run a team | `run-factory` |
| Repeat until it is right | `run-loop` |
| Stop now and continue later | `handoff` |
| Remember things | `decision-log`, `learn`, `wiki` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the start skill. I want WHAT. I am not sure what the best way is.

> Use the interview skill. I have an idea: WHAT. Ask me at most three questions, each with your suggestion.

> Use the run-factory skill. Goal: WHAT. At most 3 agents, 60 minutes. Show me the plan first.

> Use the handoff skill. I stop for today. Write down where we are, so that someone else can go on.

## The agents

| Agent | Job |
|---|---|
| `factory-manager` | Runs a whole job from goal to joined, checked result: splits it, starts the right agents with clear briefs, checks what comes back and reports honestly. |
| `integrator` | Joins finished pieces from several agents or branches into one working result: the order, one piece at a time, real conflicts, quiet conflicts that merge cleanly, and proof on the joined state. |
| `planner` | Turns a goal or spec into small ordered tasks with an owner, files, needs, a check and a risk, after looking at the real code. |
| `tracker` | Gives an honest picture of a running job from the board, the files and the check results: what is done, moving, stuck, late or going in circles, and what the owner must decide. |

To work as the manager from the first message:

```
claude --agent factory-manager
```

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `DECISION.md` | `decision-log` |
| `BRIEF.md` | `delegate` |
| `HANDOFF.md` | `handoff` |
| `PLAN.md` | `make-plan` |
| `SPEC.md` | `spec` |

## Install only this department

In Claude Code:

```
/plugin install csa-factory-floor --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
