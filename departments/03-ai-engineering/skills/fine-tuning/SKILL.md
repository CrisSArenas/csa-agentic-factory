---
name: fine-tuning
description: "Decides if training a model is worth it, and does it with clean data and honest tests. Use when good prompts and search still miss the target, or a smaller and cheaper model is needed."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Fine tuning

## When to use

- You have a test set, a good prompt and a clear gap.
- You need a fixed style or format, or lower cost at high volume.
- Not for teaching facts that change. Use the `rag` skill.

## Steps

1. Write the score of the best prompt. This is what training must beat.
2. Collect examples of input and perfect output. Quality beats quantity. Begin with a few hundred.
3. Check the rights to use this data, and remove personal details and secrets.
4. Keep test examples apart. Make sure no near copies are in both sets.
5. Train a small run first. Look at real outputs, not only at the loss number.
6. Compare with the baseline on your cases, and on general tasks it must not forget.
7. Count the full cost: training, hosting, updates and repeating it for the next model.
8. Save data version, settings and result together.

## Done when

- It beats the best prompt on hidden cases by a clear amount.
- You can repeat the training from your notes.

## Common mistakes

- Training to fix a bad prompt.
- Examples that disagree with each other.
- Nobody planned who will train it again in six months.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
