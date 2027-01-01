---
name: model-choice
description: "Picks a model by testing real tasks for quality, speed, cost and privacy. Use when starting an AI feature, or when the current model is too slow, too expensive or not good enough."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Model choice

## When to use

- A new feature, a new model release or a growing bill.

## Steps

1. Write the needs: quality limit, maximum wait, maximum cost per use, where data may go, and input types.
2. Remove the models that break a hard rule, such as privacy or region.
3. Look up current names, prices and limits in the providers' own docs. They change often, so do not trust memory.
4. Test three: one strong, one medium, one small. Use your own cases from the `evals` skill.
5. Count the full cost: input, output, retries and the time to fix mistakes.
6. Choose the cheapest one that passes the limit.
7. Put the model name in one setting, and plan for the day it is switched off.

## Mixed setups

Send easy cases to a small model and hard ones to a strong one. Do this only if you can tell them apart by a rule you have tested.

## Done when

- A table compares at least two models on your own cases.
- Changing the model is one setting and one test run.

## Common mistakes

- Choosing from public rankings alone.
- Comparing prices without counting the output length.
- Spreading the model name over twenty files.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
