---
name: test-first
description: "Writes a failing test before the code so you know that the test and the code both work. Use when adding behavior or fixing a bug in code that can be tested."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Test first

## When to use

- New logic, rules, calculations and APIs.
- Every bug fix.
- Skip it for throwaway experiments and pure styling.

## Steps

1. Write one test for one behavior. Name it as a sentence: "refuses an expired coupon".
2. Run it. It must fail for the right reason. A typing error is not the right reason.
3. Write the least code that makes it pass.
4. Run it again, together with the tests around it.
5. Clean up the code while everything stays green.
6. Take the next behavior.

## Good and bad

| Good | Bad |
|---|---|
| Calls the code as a user would | Checks private details |
| Expected value written by hand | Expected value calculated by the same code |
| One reason to fail | Ten checks in one test |
| Fails when the feature breaks | Passes even if you delete the code |

## Done when

- You saw each test fail before it passed.
- Deleting the new code would turn a test red.

## Common mistakes

- Writing ten tests at once. You learn nothing between them.
- Replacing so many parts with fakes that only the fakes are tested.
- Writing the code first and a matching test afterwards.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
