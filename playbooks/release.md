# Playbook: release

**Result:** users have the new version, it works, and you could have gone back at any time.

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | What is in it, and who is affected? | `release-lead` | The list is complete |
| 2 | Run all checks on exactly this version | `factory gate` | PASSED |
| 3 | Security | `security-diff`, `dependency-risk`, `secret-sweep` | Nothing serious is open |
| 4 | Changes to data | `schema-change` | The old version still works with it |
| 5 | The way back | `rollout` | Tried |
| 6 | Signals and alerts | `observability` | Normal values are known |
| 7 | **Ask:** go? | owner | Yes |
| 8 | Release, in steps if it is risky | `ship`, `rollout` | Each step is decided by numbers |
| 9 | Check the real system as a user | `browser-check` | The main task works |
| 10 | Docs and changelog | `docs-sync` | A new user is not confused |
| 11 | After a day: look back | `learn` | One thing to improve |

**Something is wrong?** Go back first, then open the `incident` skill.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
