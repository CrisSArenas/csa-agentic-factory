---
name: ai-cost
description: "Lowers the cost and waiting time of AI features without losing quality. Use when a model bill grows, answers are slow, or before opening a feature to many users."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# AI cost

## When to use

- Before a launch, or when the bill surprises someone.

## Steps

1. Measure first: cost and time per request, per feature and per user.
2. Find the largest part. It is often long input or retries.
3. Send less: remove old history, unused tools and repeated text.
4. Put the parts that never change at the start of the prompt, so that the provider can reuse them.
5. Limit the output length. Ask for data, not for an essay.
6. Use a smaller model where the test score stays above the limit.
7. Save answers to repeated questions. Never share them between users with different rights.
8. Move work that can wait to the provider's batch option.
9. Set a limit per user and per day, and an alert before it is reached.

## Cost per result

```
cost per good result = (all calls, including failed ones) / (results that were right)
```
A cheap model that fails half the time can be the expensive one.

## Done when

- Cost and quality are shown together, before and after.
- A limit exists, and you saw it stop something.

## Common mistakes

- Cutting cost without running the `evals` skill again.
- Agents that repeat without a limit.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
