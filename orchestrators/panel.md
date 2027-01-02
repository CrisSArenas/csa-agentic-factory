# Panel

Several agents judge the same thing without seeing each other's answers.

```
            +-> reviewer A (correct?) --+
the work ---+-> reviewer B (safe?)    --+-> one decision
            +-> reviewer C (simple?)  --+
```

## Use it when

- One pair of eyes is not enough
- The decision is expensive or hard to undo

## Say this to begin

```
Use the panel orchestrator for WHAT (commit, plan, document). Goal of the work: ONE SENTENCE.
Three members, at the same time, without seeing each other: correctness, security, users.
Each one: at most five points, each with proof, and what was not looked at.
Do not tell them what I think. Show me the points where they disagree.
```

## How to run it

1. Write the question. Everyone receives the same material.
2. Give each member a different view.
3. Start them at the same time. Nobody sees another answer or your opinion.
4. Ask for evidence with each point.
5. Collect. Check each serious point yourself.
6. Keep the views separate in the report. Three friendly views do not cancel one proven danger.
7. Decide, and write down the reason.

## Good panels

| For | Members |
|---|---|
| A change to payment | `review-lead`, `code-auditor`, `performance-checker` |
| A plan for a large project | `skeptic`, `architect`, `cloud-cost-specialist` |
| A new AI agent | `agent-systems-lead`, `agent-defender`, `eval-engineer` |
| A database migration | `database-lead`, `data-modeler`, `incident-responder` |
| A page for customers | `frontend-builder`, `spec-reviewer`, `docs-writer` |

## Example of the result

| Point | Who | Proof | Decision |
|---|---|---|---|
| The same payment can arrive twice | Security | Sent twice in test, two entries | Must be repaired |
| The page needs 1.9 s | Speed | Three runs | Later, goal is 2 s |
| Name `handler2` | Correctness | - | Taste. Ignored |

*Made up.* One proven point decides, not the number of points.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| All say the same | The same question three times | Different views, or different material |
| All are friendly | They heard that you like it | Say nothing about your opinion |
| 40 points | No limit | Five each, sorted by harm |
| They contradict each other | Often both are right, for different goals | You decide. That is why you have a panel |
| The votes are counted | It feels fair | One member with proof beats three without |

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
