# 15 Reliability

Goals that users feel, eyes that see, people who sleep, and failures that were tried before they come by themselves.

**An outage is going on right now?** `incident-commander` leads, and the skill `incident` has the steps.

| You want to | Use |
|---|---|
| Decide how reliable something must be, and when to wake somebody | `slo-design` |
| See what happens: numbers, logs, dashboards | `monitoring-stack` |
| Find where one request loses its time | `distributed-tracing` |
| Build a night duty that does not break people | `on-call` |
| Know if it holds, and when it is full | `capacity-planning` |
| Break it on purpose, in a safe way | `failure-testing` |
| Come back when everything is gone | `disaster-recovery` |

Agents: `reliability-lead`, `slo-engineer`, `monitoring-specialist`, `incident-commander`, `capacity-planner`.

## Scripts

Plain Python without extra packages. They only calculate:

| Script | Question |
|---|---|
| `slo_calc.py` | How much may go wrong, and at which speed do we wake somebody? |
| `forecast.py` | On which day is it full, and when must we decide? |

## Install only this department

In Claude Code:

```
/plugin install csa-reliability --marketplace CrisSArenas/csa-agentic-factory
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
