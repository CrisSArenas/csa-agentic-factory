# Playbook: new app

**Result:** a small first version that real people can use, with checks and a safe base.

## Say this to begin

```
Use the new-app playbook. I want an app for WHOM, so that they can WHAT.
Today they do it with WHAT THEY USE NOW. It must never WHAT WOULD BE TERRIBLE.
Ask me at most three questions at a time, each with your suggestion.
```

Do not describe screens yet. The problem and the first real user are worth more than twenty wishes.

## The steps

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Understand the problem and the first user | `interview` | Goal and limits are agreed |
| 2 | Write the spec for the smallest useful version | `spec` | Each promise has a check |
| 3 | **Ask:** is this the right first version? | owner | Yes |
| 4 | Choose the structure | `architecture`, `architect` | One page with reasons |
| 5 | Look for dangers | `threat-model` | Top risks have owners |
| 6 | Create the project with checks from day one | `ci-setup`, `quality-bar` | A bad change turns red |
| 7 | Build one thin path through everything | `build`, `test-first` | The path runs |
| 8 | Plan and build the rest | `make-plan`, `run-factory` | All checks in the spec pass |
| 9 | Look at it in a real browser | `browser-check`, `accessibility` | All states were seen |
| 10 | Review | `review-code`, `security-diff` | No must-fix left |
| 11 | **Ask:** release? | `ship` | The real system was checked |

**Stop and think again when** step 7 takes more than twice as long as expected. The structure may be wrong.

## Where you are needed

| Step | You decide | Give it ten minutes, because |
|---|---|---|
| 1 | Who the first user is | Everything else follows from it |
| 3 | What is **not** in the first version | This saves more time than any tool |
| 4 | Things that are hard to change: where data lives, who owns it | Later it costs weeks |
| 11 | May real people use it? | It cannot be taken back quietly |

Between these, the agents work alone and come back with results, not with questions.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| The list of features grows each day | The first user was never named | Go back to step 1. One person, one task |
| Four weeks, and nothing can be clicked | Built layer by layer | Step 7 again: one field, from the page to the database |
| Everything is green, and it feels wrong | Nobody has used it | Let a real person do the main task. Watch, and say nothing |
| The agents ask about the same thing again | A decision was never written down | `decision-log`, one line |
| A large framework is proposed on day one | Someone plans for a million users | Ask for the number of users in the first month |

## The smallest version

Steps 1, 2, 4, 7, 9 and 11, with one agent, and without an orchestrator. A page with one form and one table is often enough to learn whether anyone wants it.

## What you have at the end

- A running app that one real person has used
- A spec with checks, and all of them green
- One page that explains the structure and its reasons
- Checks that stop a bad change, and a way back
- A list of what was left out on purpose

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
