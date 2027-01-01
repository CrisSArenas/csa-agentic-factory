# Rules for software work

## Who does what

| Need | Agent |
|---|---|
| Split a feature | `software-lead` |
| A decision that is hard to change | `architect` |
| Server, API, database code | `backend-builder` |
| Screens and flows | `frontend-builder` |
| Tests for risky or old code | `test-engineer` |
| Something is broken | `debugger` |

## Normal order

`architecture` (only if new) -> `api-design` (only if shared) -> `build` with `test-first` -> `browser-check` -> `review-code`

## Rules that are never skipped

1. Follow the style of the project, even if you prefer another one.
2. Write the least code that solves the task.
3. Check every input where it enters the system.
4. Every outside call has a time limit.
5. A bug fix comes with a test that fails without it.
6. New packages need a reason. Check the `dependency-risk` skill.
7. What users see must be seen by you first.
8. Run the checks before the first change. What was red before is known.
9. Each access by id asks: does this record belong to this user? Tried with a second user.
10. Form and behavior never change in the same step.
11. What you notice beside the way goes onto the board, and not into this change.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
