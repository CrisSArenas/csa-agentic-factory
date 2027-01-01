# Rules for reliability work

## Who does what

| Need | Agent |
|---|---|
| Patterns, priorities, ready to go live? | `reliability-lead` |
| Goals, budget, alarms | `slo-engineer` |
| Numbers, logs, traces, dashboards | `monitoring-specialist` |
| Leading an outage, night duty, reviews | `incident-commander` |
| Load, limits, forecasts | `capacity-planner` |

## Normal order

What do users need -> number for it -> goal -> alarm -> what breaks it? -> try it -> repair -> try it again -> by itself

## Rules that are never skipped

1. Begin with the user, and not with the server.
2. In an outage: first make it smaller, then look for the cause.
3. One person leads, and does not type.
4. One change at a time, with the time written down.
5. No alarm wakes somebody if it can wait until the morning.
6. No experiment and no load test without a yes, a limit of harm and a stop that was tried.
7. Never test systems that are not ours.
8. "Automatically" counts only if somebody has seen it, with a date.
9. Reviews look for what made a mistake possible. Never for a guilty person.
10. Numbers: percentiles, shares, totals. No averages of averages.
11. No secrets and no personal data in logs, labels, traces or reports.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
