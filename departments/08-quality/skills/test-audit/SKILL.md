---
name: test-audit
description: "Finds tests that protect nothing and important behavior with no test. Use when bugs escape although tests are green, or when the tests are slow or unreliable."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Test audit

## When to use

- Green tests and unhappy users.
- People ignore red tests because "it's always like that".

## Steps

1. List the five things that would hurt most if they broke. Is there a test for each?
2. Break the code on purpose in those places. Do the tests notice?
3. Look for the signs in the table.
4. Run the tests five times, and in another order. Write down the ones that change.
5. Measure the slowest ten.
6. Propose: delete, repair, move or add. Explain each one.
7. Repair the unreliable ones first. They destroy the trust in all the others.

## Signs of an empty test

| You see | Problem |
|---|---|
| No check at the end | It only tests that nothing crashes |
| Expected value comes from the same code | It always agrees with itself |
| Everything is replaced by fakes | It tests the fakes |
| A huge saved output that is always updated | Nobody reads it |
| Skipped for months | It is not a test |

## Done when

- Each of the five important things has a test that you have seen fail.
- No test changes its result by luck.

## Common mistakes

- Chasing a coverage percentage. Code can run without being checked.
- Deleting tests without saying what is no longer protected.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
