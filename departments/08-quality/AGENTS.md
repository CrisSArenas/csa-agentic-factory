# Rules for quality work

## Who does what

| Need | Agent |
|---|---|
| One verdict on a change | `review-lead` |
| Was everything built? | `spec-reviewer` |
| Argue against a decision | `skeptic` |
| Speed, size, cost | `performance-checker` |
| Less code | `simplifier` |

## Normal order

`spec-check` -> `review-code` -> `simplify-code` -> `test-audit` (from time to time)

## Rules

1. The one who built it does not approve it.
2. Every problem needs proof: a command, a line or an input.
3. Say what was not checked.
4. Keep the results of separate reviewers separate. One good score must not hide a bad one.
5. Never make a check weaker to make it pass.
6. The easier it is to undo, the lighter the review.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
