---
name: test-first
description: "Builds behavior in small steps with a test that fails first, then the least code, then tidying, so that each test has proven that it can catch the fault. Use for new logic, rules, calculations and APIs, for every bug fix, before changing old code without tests, when tests exist but catch nothing, or to decide what kind of test fits."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Test first

A test that you have never seen red proves nothing. Perhaps it tests the wrong thing, perhaps nothing at all. So: first red, for the right reason. Then the least code. Then tidy up. The order has a second effect, which is worth even more: you use your own function before it exists, and notice at once whether it is pleasant.

## When to use

- New logic, rules, calculations, APIs
- Each repair of a fault
- Before changing old code that has no tests
- "We have 800 tests, and the faults come anyway"

Not for: trials that you throw away, pure looks, a script for once. Texts and looks are checked by looking: `browser-check`. AI answers: `evals`.

## Safety first

Tests never touch real systems: no production database, no real mails, no payments. An address in a test ends with `.test` or `example.com`. Check what the settings in the test environment point to, before you start tests of others.

## Steps

### 1. List of behaviors

Five to ten sentences. "Refuses an expired coupon." "Takes the cheaper one of two." From the spec, and from: empty, one, many, edge, wrong, twice, not allowed.

### 2. The simplest one

Write **one** test. Name = the sentence. Expected value calculated by hand.

```ts
test("refuses a coupon that ended yesterday", () => {
  const cart = cartWith({ price: 10_00 });
  const result = applyCoupon(cart, { percent: 10, endsOn: "2026-05-03" }, { today: "2026-05-04" });
  expect(result).toEqual({ ok: false, reason: "expired" });
});
```

### 3. Red

Run it. Does it fail for the **right** reason? "applyCoupon is not a function" is the first step. Then it must say: expected "expired", got `ok: true`.

### 4. Least code

So that it becomes green. Also if it looks silly. The next test forces the rest.

### 5. Green

This one, and all around it.

### 6. Tidy up

Names, doubles, in test and code. Everything stays green. No new behavior.

### 7. Next one

Two to ten minutes for a round. Longer? The step was too large.

### 8. Edges last, but surely

On the last day itself: valid or not? Exactly that is where faults live, and where nobody has decided. Ask.

### 9. Try the tests

Make the code wrong on purpose: `>` instead of `>=`, take a line out. Does a test turn red? If not, one is missing.

### 10. For a repair

First the test that shows the fault. Red. Then repair. Otherwise you do not know that it was this one.

## Done when

- You saw each new test red, for the right reason
- Deleting or turning a line of the new code makes a test red
- Tests run in seconds, in each order, without the network
- The names together read like the spec

## Common mistakes

- Ten tests at once. You learn nothing between them.
- Expected value calculated with the same formula as in the code.
- Everything replaced: then only the replacements are tested.
- Testing how, and not what: each tidying up breaks 30 tests.
- Code first, then a test that fits to it.

## Files

| Open | When |
|---|---|
| [references/kinds.md](references/kinds.md) | Which kind of test, what to replace, old code |
| [references/failures.md](references/failures.md) | Tests that lie, annoy, or catch nothing |
| [references/by-language.md](references/by-language.md) | One test, the clock, the database, random values |
| [references/example.md](references/example.md) | A rule for parking fees, step by step |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
