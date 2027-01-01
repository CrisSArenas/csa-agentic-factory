---
name: multi-agent-design
description: "Designs a team of agents that is better than one agent, with clear roles and handoffs. Use when one agent is measurably not enough."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Multi agent design

## When to use

- Work can be split into separate parts.
- A fresh, independent check is needed.
- One context is too small for the job.

## Steps

1. Measure one good agent first. This is what the team must beat.
2. Name the reason for more agents: speed, independence or focus. No reason, no team.
3. Choose the pattern from [ORCHESTRATION.md](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/ORCHESTRATION.md).
4. Give each role one job, its own tools and its own limits.
5. Define the handoff as data with fixed fields, not as a chat.
6. Keep the state outside the agents, on a board or in a table.
7. Decide what happens when a member fails, is late or is wrong.
8. Set one budget for the whole team.
9. Compare the team with the single agent: quality, time and cost.

## Handoff

```json
{ "task": "T-07", "result": "done", "changed": ["src/cart.ts"], "proof": "npm test: 42 passed", "open": ["tax rules for Canada"] }
```

## Done when

- The team beats the single agent by enough to pay for itself.
- Any member can be restarted without losing the work.

## Common mistakes

- Agents that discuss with each other without an end.
- The same model with the same context as an "independent" check.
- Everybody can change everything.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
