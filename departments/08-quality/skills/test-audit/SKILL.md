---
name: test-audit
description: "Checks whether a test collection really protects the product: breaks important code on purpose, finds empty, unreliable, slow and missing tests, and hands back a short plan of what to delete, repair, move or add. Use when bugs reach users although tests are green, when people restart red tests until they pass, when tests are slow, before trusting agents to change code, or when a coverage number is used as proof."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Test audit

A test is an alarm. You do not judge an alarm by its number of wires, but by one question: **does it ring when somebody breaks in?** So this audit breaks things on purpose and listens. Coverage only says which lines were run. It does not say that anybody looked at the result.

## When to use

- Users find mistakes, and all tests are green
- "Just start it again, it's sometimes red"
- The tests take so long that people skip them
- Agents should change code on their own, and the tests are the only net

Writing tests for a new feature: `test-first`. Setting limits for the project: `quality-bar`. Does the product fit the spec: `spec-check`.

## Safety first

Break code only in a copy or on your own branch, and check at the end that nothing of it remains. Look where the tests go: do they use a real database, real mails, real payments? Then stop and report it at once. Do not delete a test before you can say what it protected.

## Steps

### 1. What would hurt?

With the owner, name the five to ten worst things: money wrong, others' data visible, orders lost, nobody can sign in. This list leads the audit, and not the list of files.

### 2. Overview

How many tests, how long, which kinds, how many skipped and since when? Three runs: always the same result?

### 3. Break on purpose

For each of the worst things, find the line that prevents it. Change it, run the tests, write down the result, put it back. How: [breaking](references/break.md).

| Result | Meaning |
|---|---|
| Red, with a clear message | Protected |
| Red, but somewhere quite different | Protected by luck |
| Green | **Hole** |

### 4. Look for empty tests

Without a check, with an expected value from the program itself, with only stand-ins. Signs in [empty tests](references/signs.md).

### 5. Find the unreliable ones

Run ten times, in random order, alone and together, side by side. Each one that changes gets a cause: time, order, shared data, network, chance.

### 6. Time

The ten slowest. Why? Waiting with a fixed time, the whole system for one calculation, the same preparation each time.

### 7. Judge

One word for each remarkable test: **keep, repair, move, delete**. And for each hole: **add**. With a reason and what it protects.

### 8. Order

1. Unreliable ones, because they destroy trust in all others
2. Holes in the worst things
3. Empty ones that pretend to be safe
4. Slow ones

### 9. Prove it

Each new or repaired test was seen **red** once, for the right reason.

## Done when

- For each of the worst things you know: protected or hole
- Ten runs in a row have the same result, or the rest has a cause and an owner
- Nothing is skipped without a date and a name
- Your changes for the trial are gone: `git status` is clean

## Common mistakes

- Raising coverage with tests that check nothing.
- Repairing an unreliable test with a longer waiting time.
- Testing each small function, and never the way of the user.
- Deleting 200 tests without a list of what they protected.
- Three automatic repeats, and nobody sees any more that something is broken.

## Files

| Open | When |
|---|---|
| [references/break.md](references/break.md) | Which changes, by hand or with a tool |
| [references/signs.md](references/signs.md) | Empty, unreliable and slow tests, with repairs |
| [references/failures.md](references/failures.md) | Huge collection, no time, no tests, dispute |
| [references/example.md](references/example.md) | 1,140 green tests and a wrong invoice |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
