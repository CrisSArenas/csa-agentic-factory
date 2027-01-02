# 15 Reliability

Goals that users feel, eyes that see, people who sleep, and failures that were tried before they come by themselves.

**An outage is going on right now?** `incident-commander` leads, and the skill `incident` has the steps.

| You want to | Use |
|---|---|
| Decide how reliable something must be, and when to wake someone | `slo-design` |
| See what happens: numbers, logs, dashboards | `monitoring-stack` |
| Find where one request loses its time | `distributed-tracing` |
| Build a night duty that does not break people | `on-call` |
| Know if it holds, and when it is full | `capacity-planning` |
| Break it on purpose, in a safe way | `failure-testing` |
| Come back when everything is gone | `disaster-recovery` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the slo-design skill. How reliable does WHAT have to be? Ask me what an hour costs.

> Use the on-call skill. Our people are called every night. Look at the last three months.

> Use the capacity-planning skill. On DATE we expect ten times as many visitors.

> Use the disaster-recovery skill. What if our region, our provider or our login is gone?

## The agents

| Agent | Job |
|---|---|
| `reliability-lead` | Leads reliability work: finds out how reliable something must be, where the largest risk is, and which specialist repairs it, and keeps the balance between new features and stability. |
| `capacity-planner` | Finds what gets full first, when, and what to do before a launch, sale or season: load models, limits, load tests, forecasts, headroom, overload behavior and cost. |
| `incident-commander` | Leads an outage calmly and sets up on-call so that outages become short: roles, decisions, timeline, updates, escalation, runbooks, handover and blameless reviews. |
| `monitoring-specialist` | Builds and repairs monitoring: metrics, logs, traces, dashboards, PromQL, collectors, alert routing, labels, retention and cost with Prometheus, Grafana, OpenTelemetry, Datadog or cloud tools. |
| `slo-engineer` | Turns what users need into measurable goals, error budgets and a few alerts that matter. |

## Scripts

Plain Python without extra packages. They only calculate:

| Script | Question |
|---|---|
| `slo_calc.py` | How much may go wrong, and at which speed do we wake someone? |
| `forecast.py` | On which day is it full, and when must we decide? |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `LOAD-PLAN.md` | `capacity-planning` |
| `RECOVERY-PLAN.md` | `disaster-recovery` |
| `EXPERIMENT.md` | `failure-testing` |
| `RUNBOOK.md` | `on-call` |
| `SLO.md` | `slo-design` |

## Install only this department

In Claude Code:

```
/plugin install csa-reliability --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
