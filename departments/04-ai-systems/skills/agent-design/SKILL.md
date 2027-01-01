---
name: agent-design
description: "Designs a single agent with a clear job, few tools and hard limits. Use when building an agent, or when one is unreliable."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Agent design

## When to use

- The task needs decisions that you cannot write as fixed steps.
- If you can draw the steps, build a normal program and call a model where needed.

## Steps

1. Write the job, three finished examples and one thing it must refuse.
2. Write the loop: look, decide, act, check.
3. Choose the tools. Start with reading only, and add actions one at a time.
4. Write the instructions: job, context, how to decide, when to stop, when to ask.
5. Put the limits in code: steps, time, money, allowed places.
6. Make it check its work with something real: a test, a count, a second look at the page.
7. Run ten real tasks and read every step.
8. Turn the failures into tests with the `evals` skill.

## Agent card

| Field | Example |
|---|---|
| Job | Answer refund questions |
| May read | Orders of this customer |
| May do | Open a refund up to 50 dollars |
| Must ask | Any refund above that |
| Stops after | 12 steps or 2 minutes |
| Finished when | A ticket id exists |

## Done when

- The card is complete, and the limits are in code.
- Ten real tasks were read from start to end.

## Common mistakes

- A job such as "help the user".
- Twenty tools on day one.
- No rule for being stuck, so that it repeats the same step.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
