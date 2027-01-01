---
name: spec-check
description: "Compares finished work with its spec and lists what is met, missing or extra. Use when a feature with a written goal, ticket or spec is said to be done."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Spec check

## When to use

- There is something written to compare with.

## Steps

1. Turn the spec into numbered promises. Include limits and things that must not happen.
2. For each one find the proof: a test, a run or a screenshot.
3. Try the important ones yourself.
4. Fill in the table.
5. List the extras, and ask if they should stay.
6. Send missing promises back as tasks on the board.

## Table

| # | Promise | Result | Proof |
|---|---|---|---|
| 1 | Files above 20 MB are refused | met | `test_large_upload` |
| 2 | The error appears within 1 second | cannot tell | Nobody measured it |

## Done when

- Every promise has a result and a proof, or an open task.

## Common mistakes

- Starting from the code, and finding that it does what it does.
- Changing the spec to match the code without telling anyone.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
