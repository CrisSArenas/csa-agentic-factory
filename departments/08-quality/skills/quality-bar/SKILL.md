---
name: quality-bar
description: "Writes down the minimum quality for a project as commands, so that it cannot drop quietly. Use when starting a project, before letting agents work alone, or when quality is slipping."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Quality bar

## When to use

- Agents or many people change the code.
- Every review discusses the same things.

## Steps

1. Ask the owner what must never get worse. Offer a suggestion for each one.
2. Turn each into a command with a clear yes or no.
3. Measure today's value. Start there, not with a dream number.
4. Add the commands to `checks` in `.factory/config.json`.
5. Put quick checks first and slow ones later.
6. Allow exceptions only with an owner, a reason and an end date.
7. Protect the bar. Changes to the checks, the tests and the limits need the owner's approval.
8. Raise it when the real value has improved.

## Example `QUALITY.md`

| What | Command | Limit |
|---|---|---|
| Tests | `npm test` | all pass |
| Types | `npx tsc --noEmit` | no errors |
| Page size | `node scripts/size.js` | 200 KB |
| Serious package problems | `npm audit --audit-level=high` | 0 |

## Quiet ways to lower the bar

Skipped tests, higher limits, new "ignore" comments, caught and hidden errors, deleted checks. `factory gate --base main` finds deleted and skipped tests. Look for the rest in the review.

## Done when

- Each line can be checked with one command.
- You saw each command fail once.

## Common mistakes

- Rules without a command.
- A bar so high that everyone asks for exceptions.
- Letting the one who is measured change the measurement.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
