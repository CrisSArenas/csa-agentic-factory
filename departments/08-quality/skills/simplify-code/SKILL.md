---
name: simplify-code
description: "Makes working code smaller and clearer without changing what it does: pins the behavior first, deletes what nobody uses, reuses what exists, removes layers with one user and options with one value, in small steps with checks after each one. Use after a feature works, when code from an agent is too heavy, when people are afraid to touch a file, or when someone says 'this is too complicated'."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Simplify code

Every line has to be read, tested and kept for years. So the best line is the one that is gone. But simple does **not** mean short: simple is what a tired colleague understands at the first reading. And the work has one fixed border: **what the program does for others stays exactly the same.** If you want to change the behavior, that is another task.

## When to use

- A feature works, all checks are green, and the code is heavier than the problem
- An agent delivered 600 lines for something that needs 150
- "Nobody dares to touch this file"

Changing the structure for a planned feature: `refactor`. Too slow: `performance`. Find mistakes: `review-code`. Plan new structure: `architecture`.

## Safety first

Save the state first, on its own branch. Never delete code whose reason you do not know, before you have looked for the reason. Code for security, money, law and data loss often looks superfluous. Deleting saved data is not simplification: always ask the owner.

## Steps

### 1. Green at the start

Run all checks. Red? Then stop, because you would not notice what you break.

### 2. Say what it does

Two sentences, without the word "and" ten times. If you cannot, read on. What you cannot explain, you must not simplify.

### 3. Pin the behavior

Are there tests for the places that you want to touch? If not, write some that record what happens **today**, strange things included. See [safety net](references/net.md).

### 4. Look for weight

Measure roughly: lines, files, branches, layers between the entrance and the effect. Look for the kinds in [what can go](references/cuts.md). Make a list, with the gain and the risk.

### 5. Ask about the reason

For each item: who uses it? When did it come, and why? `git log -S "name"` and `git blame` tell more than guessing. Used from outside, by configuration or by name in a text? Then searching the code is not enough.

### 6. In this order

```
delete  >  use what exists  >  merge  >  shorten  >  rename
```

What you delete does not need a better name.

### 7. One step, one check, one commit

Small steps, each one green. After something red: take the step back, do not repair on top of it.

### 8. Compare

The same outputs as before for the same inputs, including errors. Let somebody who does not know the code read it: faster?

### 9. Stop

When the next step is only taste, or saves three lines and costs a new idea.

## Done when

- All checks are green, and no check was made weaker
- Less to read: say how much, in lines and in layers
- Nobody outside has to change anything
- What you left on purpose is written down with its reason

## Common mistakes

- Everything in one clever line.
- Two places that look alike are merged, although they change for different reasons.
- "We'll need it some day." Git keeps it.
- Simplifying and a new feature in one change. Nobody can check that.
- Deleting the strange `if` that handled the one large customer.
- Simplifying code that is stable and that nobody reads.

## Files

| Open | When |
|---|---|
| [references/cuts.md](references/cuts.md) | What can go, with before and after |
| [references/net.md](references/net.md) | Pinning the behavior before you cut |
| [references/failures.md](references/failures.md) | No tests, unknown reason, dispute, outside users |
| [references/example.md](references/example.md) | 212 lines become 61 |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
