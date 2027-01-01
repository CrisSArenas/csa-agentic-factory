# Playbook: fix a bug

**Result:** the cause is fixed, proven and locked with a test.

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Is it hurting users now? Limit the damage first | `incident` | The signal is normal |
| 2 | Make it fail on command | `debugging`, `debugger` | One command shows it |
| 3 | Find the cause | `debugging` | You can turn the bug on and off |
| 4 | Write the failing test | `test-first` | Red for the right reason |
| 5 | Make the smallest fix at the source | `build` | Green |
| 6 | Look for the same mistake elsewhere | `variant-hunt` | Each match has a decision |
| 7 | Review | `review-code` | Ready |
| 8 | **Ask:** release? | `ship` | The real system was checked |
| 9 | Could it have been impossible? | `learn` | One improvement, or a clear no |

**Was it a security bug?** Use `prove-patch` after step 5, and keep the details private until users have the fix.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
