---
name: refactor
description: "Improves the structure of code without changing what it does, in small safe steps. Use when code is hard to change, repeated or confusing and the behavior must stay the same."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Refactor

## When to use

- The next feature is hard because of the current structure.
- The same change always has to be made in several places.
- Do not mix it with new behavior.

## Steps

1. Say what will be easier afterwards. If you cannot, do not start.
2. Make sure tests protect the behavior. If not, write tests for what it does today, even the strange parts.
3. Make one small change: rename, move, join, split or delete.
4. Run the checks after each one.
5. For a big change: build the new way next to the old one, move the callers, then delete the old one.
6. Save each step so you can go back.
7. Compare before and after. Is it really simpler?

## Done when

- The tests pass and were not changed.
- There is less to read or fewer places to change.

## Common mistakes

- Refactoring code that works and that nobody touches.
- Joining two things that only look alike today.
- Leaving both the old and the new way in the code.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
