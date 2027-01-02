# Playbook: release

**Result:** users have the new version, it works, and you could have gone back at any time.

## Say this to begin

```
Use the release playbook for BRANCH OR VERSION. It goes to WHOM.
The worst thing that could happen: WHAT. Ask me before you publish, with the way back in the same message.
```

## The steps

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

## The question you will get

A good request for your yes fits into six lines. If a line is missing, ask for it:

```
What:      version 1.9, 14 changes, two of them touch payment
Commit:    4f2c91a, all checks green on exactly this one at 10:12
For whom:  team first, then 10 percent, then all
Risk:      a payment could fail for cards from outside the EU
Way back:  switch `new_payments` off, 20 seconds, tried today
Watching:  Ana until 18:00. Stop, if failed payments rise by 2 points
```

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| Errors rise after the release | Something in it | Go back first. Look for the cause afterwards |
| It cannot go back | The data has changed already | Next time: first add, last remove (`schema-change`). Now: repair forward, two people |
| Worked in test, fails for real | A setting or right exists only in test | Compare both lists of settings by name |
| Nobody noticed for two days | No number for the main thing users do | One alarm for it, before the next release |
| Three topics in one release | They were waiting for each other | Smaller and more often. Then each is easier to take back |

## Good habits

- Not on a Friday afternoon, and not before a holiday
- Someone who can go back is awake and there
- The old version can still read the new data
- After an hour, someone does the main task by hand, as a user

## What you have at the end

A version that runs, a person who has seen it working, a changelog that users understand, and one improvement for the next release.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
