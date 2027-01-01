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

Agents: `factory-manager`, `planner`, `tracker`, `integrator`.

To work as the manager from the first message:

```
claude --agent factory-manager
```

## Install only this department

In Claude Code:

```
/plugin install csa-factory-floor --marketplace CrisSArenas/csa-agentic-factory
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
