---
name: observability
description: "Adds logs, numbers and alerts that show if users are fine and why not. Use before something goes live, or when problems are found by users first."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Observability

## When to use

- New services and jobs.
- "We don't know why it happened."

## Steps

1. List what users need to be able to do. Measure that first.
2. For each service measure: number of requests, errors, time and how full it is.
3. Write logs as data, with time, request id, action and result.
4. Pass the same request id through all parts.
5. Never log passwords, tokens or personal data.
6. Create alerts only for things a person must act on now.
7. Give each alert a first step.
8. Cause a problem in the test system. Did you notice it, and did you find it?

## One log line

```json
{ "time": "2026-05-04T10:22:31Z", "level": "error", "request": "r_82h", "action": "pay", "result": "card_declined", "ms": 412 }
```

## Done when

- You hear about problems before users write to you.
- From an alert you reach the cause in a few minutes.

## Common mistakes

- Alerts that everyone ignores.
- Only server numbers, and nothing about users.
- Logging everything, and finding nothing.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
