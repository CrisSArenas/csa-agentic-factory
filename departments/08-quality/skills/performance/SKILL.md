---
name: performance
description: "Makes something faster or lighter with measurements before and after. Use when users wait, a limit is exceeded or costs grow."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Performance

## When to use

- There is a real complaint or a clear limit.

## Steps

1. Choose the number: load time, answer time, memory, size or cost. Choose the goal too.
2. Write one command that measures it. Use real data sizes.
3. Measure three times or more. Save the middle value.
4. Use a profiler to find the largest part.
5. Fix that part, with one change.
6. Measure again in the same way, and run the checks.
7. Stop when the goal is reached.
8. Add an automatic limit, so that it does not come back.

## Usual suspects

| Where | Look for |
|---|---|
| Web page | Large images, too much script, requests one after another |
| Server | Queries in a loop, missing index, waiting for outside services |
| Data | Reading everything to use a little |
| Build and tests | No cache, no parallel work, slow setup for each test |

## Done when

- Before and after are measured the same way, and the goal is reached.
- A check will warn if it gets slow again.

## Common mistakes

- Optimizing the part you like, not the largest one.
- Adding a cache to hide a slow query. Now you have two problems.
- Measuring on a fast laptop, when users have old phones.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
