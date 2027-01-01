---
name: simplify-code
description: "Cuts unneeded code, layers and options from working code without changing what it does. Use after a feature works, or when code is hard to follow."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Simplify code

## When to use

- The checks are green, and the code is heavier than it needs to be.

## Steps

1. Run the checks.
2. Read the code and say in two sentences what it does.
3. Ask for each part: "What breaks if I delete this?" If nothing breaks, and nobody uses it, delete it.
4. Replace own code with something the language or project already has.
5. Remove layers with only one user, and options with only one value.
6. Make names say what things are. Then remove the comments that explained them.
7. Run the checks after each step.

## Order

```
delete  >  reuse  >  merge  >  shorten  >  rename
```

## Done when

- Less code, the same behavior, all checks green.
- Someone new understands it faster.

## Common mistakes

- Clever one-line code. Short is not the same as simple.
- Removing a check whose reason you do not know.
- Mixing this with a new feature in one change.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
