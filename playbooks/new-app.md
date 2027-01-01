# Playbook: new app

**Result:** a small first version that real people can use, with checks and a safe base.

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

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
