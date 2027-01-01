---
name: learn
description: "Turns a mistake or a repeated correction into a permanent improvement. Use after a bug escaped, after the owner corrects you twice, or at the end of a large job."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Learn

## When to use

- The same mistake happened more than once.
- A problem reached the owner or the users.
- A job has ended and something was harder than it should be.

## Steps

1. Describe what happened in one line, with no blame.
2. Ask why it was possible, not who did it. Keep asking until you reach something you can change.
3. Choose the strongest fix that is worth its cost. Start at the top of this list:
   1. Make it impossible by design
   2. Let the compiler or the types catch it
   3. Catch it with an automatic check
   4. Catch it with a test
   5. Write a rule in `AGENTS.md`
4. Prove that the fix would have caught the original mistake.
5. Before adding a rule, look for one to change or remove.

## Done when

- The same mistake would now be stopped, and you showed it.
- `AGENTS.md` did not get longer without a reason.

## Common mistakes

- Writing "be more careful". That is not a fix.
- Adding a rule for something that happened once and does not matter.
- Keeping rules that nobody needs anymore.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
