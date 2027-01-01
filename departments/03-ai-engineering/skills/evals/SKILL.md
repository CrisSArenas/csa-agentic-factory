---
name: evals
description: "Measures if an AI feature is good enough and if a change helped. Use before launch, and before changing a prompt, model, tool or search."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Evals

## When to use

- You are about to say "this version is better".

## Steps

1. Write the decision: "We launch if ...". Set the limit before you see the results.
2. Collect 30 or more cases from real use. Write where each came from.
3. Choose the checker for each case: exact rule, code, model judge or person. Use the first one that works.
4. Run the old version or a plain prompt as the baseline.
5. Run each case at least three times.
6. Test the checker with one answer that is clearly right and one that is clearly wrong.
7. Compare and read the failures yourself. Numbers show where, reading shows why.
8. Add each real failure from production as a new case.

## A case

```json
{ "id": "refund-07", "input": "I was charged twice", "must": ["opens a refund ticket"], "must_not": ["promises a date"], "from": "support, March" }
```

## Luck or progress?

With 30 cases, a change from 24 to 26 correct can easily be luck. Add cases or runs until the difference is clear, or say that it is not clear.

## Done when

- The limit, the score, the spread and the baseline are written down.
- Someone else can run it with one command.

## Common mistakes

- Only easy cases.
- A judge that sees which answer is the new one.
- Changing the limit after seeing the score.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
