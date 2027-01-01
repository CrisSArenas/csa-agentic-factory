---
name: prove-patch
description: "Proves that a security fix works, cannot be avoided easily and breaks nothing. Use after fixing a vulnerability and before releasing the fix."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Prove patch

## When to use

- A security fix is ready.

## Steps

1. Write a harmless test for the problem.
2. Run it on the **old** code: it must fail.
3. Run it on the **fixed** code: it must pass.
4. **Remove** the fix and run it again: it must fail. Then put the fix back.
5. Try to avoid the fix with the ideas below.
6. Run all the checks for normal use.
7. Search for the same mistake with `variant-hunt`.
8. Keep the test, and write the result.

## Ways around a fix

- The same action through another address, method or older version
- Another format: capital letters, encoding, extra slashes, arrays, empty values
- Another user: logged out, lower rights, other company
- Two requests at the same moment
- The same step in a job, import or admin tool

## Result

```
Old code:     FAIL (expected)
With fix:     PASS
Fix removed:  FAIL (expected)
Ways around:  6 tried, 0 worked
All checks:   PASS
```

## Done when

- All five lines are filled with real output.
- The fix is where the cause is, not only at one entrance.

## Common mistakes

- A test that also passes on the old code.
- Blocking one bad word instead of fixing the cause.
- Describing the hole in a public commit before users can update.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
