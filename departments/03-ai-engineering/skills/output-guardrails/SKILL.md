---
name: output-guardrails
description: "Checks what a model says before it reaches a user, a database or a command. Use when model output is shown to customers or used by code."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Output guardrails

## When to use

- The output is shown, saved, sent or executed.

## Steps

1. List where the output goes, and the worst thing that could happen there.
2. Treat the output like text from a stranger.
3. Check the shape with a schema. Reject what does not fit.
4. Check the meaning with code: allowed values, real ids, limits on amounts.
5. Protect the place it goes to: escape for HTML, use parameters for SQL, allow a fixed list of actions.
6. Ask a person before money, messages, deletions or legal and medical advice.
7. Decide what happens when a check fails: try once more, give a safe answer, or hand over to a person.
8. Log the blocked cases without personal data and review them every week.

## Example

```python
order = Order.model_validate_json(answer)          # shape
if order.id not in allowed_order_ids(user):        # rights
    raise PermissionError("not your order")
if order.refund > order.paid:                      # meaning
    return ask_a_person(order)
```

## Done when

- No output reaches a dangerous place without a check in code.
- You tried bad outputs and saw them stopped.

## Common mistakes

- Asking the same model if its own answer is safe, as the only check.
- Showing raw model HTML in a page.
- Retrying forever when the format is wrong.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
