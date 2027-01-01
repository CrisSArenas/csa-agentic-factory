# Panel

Several agents judge the same thing without seeing each other's answers.

```
            +-> reviewer A (correct?) --+
the work ---+-> reviewer B (safe?)    --+-> one decision
            +-> reviewer C (simple?)  --+
```

## Use it when

- One pair of eyes is not enough.
- The decision is expensive or hard to undo.

## How to run it

1. Write the question. Everyone receives the same material.
2. Give each member a different view: correctness, security, cost, users.
3. Start them at the same time. Nobody sees another answer or your opinion.
4. Ask for evidence with each point.
5. Collect. Check each serious point yourself.
6. Keep the views separate in the report. Three friendly views do not cancel one proven danger.
7. Decide, and write down the reason.

## Example

Before releasing a payment change: `review-lead`, `code-auditor` and `performance-checker`.

## Watch out

- Counting votes. One member with proof beats three without.
- Using the same agent with the same question three times. You get the same blind spot.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
