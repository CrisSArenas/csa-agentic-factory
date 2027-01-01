---
name: agent-tracing
description: "Records what an agent did, why and at what cost, so that failures can be understood. Use before an agent runs alone, or when its behavior cannot be explained."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Agent tracing

## When to use

- An agent works without a person watching, or serves customers.

## Steps

1. Give each run one id, and pass it to all tools and helpers.
2. Record every step with the fields below.
3. Hide secrets and personal data before writing.
4. Record the versions of prompt, model and tools.
5. Build one view that shows a run from top to bottom.
6. Count each day: success, cost, time, steps, and actions refused.
7. Alert on a cost jump, repeated steps and a falling success rate.
8. Turn each important failure into a test case.

## One step

```json
{ "run": "r_19", "step": 4, "parent": 1, "kind": "tool", "name": "find_orders", "ms": 320, "tokens_in": 2100, "tokens_out": 85, "cost_usd": 0.004, "ok": true }
```

## Done when

- For any run you can say what happened in five minutes.
- You know the cost of one successful result.

## Common mistakes

- Logging everything forever, including private data.
- Recording only errors. Strange successes teach more.
- Nobody reads the traces.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
