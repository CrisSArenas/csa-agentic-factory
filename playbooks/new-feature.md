# Playbook: new feature

**Result:** the feature works, is tested, and did not break anything.

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Make the goal clear. Skip it if it already is | `interview` | One sentence, plus what is not included |
| 2 | Write a short spec | `spec` | Each promise has a check |
| 3 | Plan from the real code | `make-plan`, `planner` | Tasks with owner, files and check |
| 4 | Several separate tasks? Divide them | `divide-work` | No shared files |
| 5 | Build | `build` with `test-first`, or `run-loop` | The checks are green |
| 6 | See it working | `browser-check` | Evidence |
| 7 | Compare with the spec | `spec-check` | Every promise is met |
| 8 | Review. Add security for risky parts | `review-code`, `security-diff` | Ready |
| 9 | Remove what is not needed | `simplify-code` | Still green |
| 10 | **Ask:** merge? | `ship` | Merged, docs updated |

**Small feature?** Use steps 1, 5, 6, 8 and 10.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
