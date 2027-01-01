---
name: write-skill
description: "Writes a skill that agents find at the right moment and that really changes the result. Use when you explain the same way of working again and again."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Write skill

## When to use

- You gave the same instructions three times.
- There is a method that agents do not follow by themselves.

## Steps

1. Do the task without the skill first. Write down where the agent went wrong.
2. Write only what fixes that.
3. Write the description: what it does, then "Use when", with the words a user would really type.
4. Write the steps as actions, and a finish that can be checked.
5. Keep it to about one page. Move long material to a file that is opened only when needed.
6. Test when it opens: five requests that should open it, and five similar ones that should not.
7. Compare the work with and without it. No difference means delete it.
8. Run `factory scan` on it before you share it.

## Shape

```
---
name: small-letters-and-hyphens
description: "What it does. Use when ..."
---
When to use, Steps, Done when, Common mistakes
```

## Done when

- It opens when it should and stays closed when it should not.
- There is an example where it made the result better.

## Common mistakes

- Explaining things the model already knows.
- A description that tells the whole method, so that the agent never opens the file.
- Words in capital letters instead of a reason.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
