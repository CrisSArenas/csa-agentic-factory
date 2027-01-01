# Rules for the factory floor

## Who does what

| Need | Agent |
|---|---|
| Run the whole job | `factory-manager`, always in the main session |
| Turn a goal into tasks | `planner` |
| Honest status | `tracker` |
| Join finished pieces | `integrator` |

## Normal order

`start` -> `interview` (only if unclear) -> `spec` -> `make-plan` -> `divide-work` -> `run-factory` -> `handoff`

## Rules that are never skipped

1. One task has one owner, one result and one check.
2. Only the manager starts other agents.
3. Two agents never change the same file at the same time.
4. Three agents at once is the default. More needs a reason.
5. The board is the truth. If it is not on the board, it is not happening.
6. "Done" means the check passed in front of you.
7. Three failures with the same cause mean stop and ask.
8. Agents work in copies, on own branches. Merging, releasing, deleting and sending need a yes of the owner.
9. Number of agents, time and money are limited before the start.
10. What was not reached stands in the report, and not in a footnote.
11. What was learned changes something: design, check, test. A rule only at the end.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
