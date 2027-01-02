# 01 Software

Builds apps, APIs and screens, from design to tested code.

| You want to | Use |
|---|---|
| Design a system | `architecture` |
| Design an API | `api-design` |
| Build a feature | `build` with `test-first` |
| Build a screen | `frontend`, then `browser-check` |
| Find a bug | `debugging` |
| Clean up code | `refactor` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the build skill. Customers should be able to WHAT. Find something similar in this project and do it the same way.

> Use the debugging skill. When I DO THIS, I see THIS, and expected THAT. First show me the fault with one command.

> Use the refactor skill for FILE. Afterwards it should be easier to WHAT. Behavior stays the same.

> Use the api-design skill. A partner needs WHAT from us. Show me the calls before any code.

## The agents

| Agent | Job |
|---|---|
| `software-lead` | Splits software work between design, server, screens and tests, settles what they share before anyone builds, and sets order and risk. |
| `architect` | Designs the shape of systems from real numbers, writes down the few decisions that are hard to undo with their price, and reviews the designs of others. |
| `backend-builder` | Builds server code in thin, tested slices: endpoints, rules, database access, jobs and integrations, with checks at the border, rights on each record and safe repeats. |
| `debugger` | Finds the real cause of a fault with a command that shows it, a smaller case, written theories and proof, then repairs it at the source with a test. |
| `frontend-builder` | Builds screens and flows that people understand, with real words, all states, keyboard and phone, and looks at them in a browser before calling them done. |
| `test-engineer` | Builds tests that catch real faults: protects old code before it is changed, closes gaps in risky places, makes flaky or slow suites trustworthy, and proves tests by breaking the code. |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `CALLS.md` | `api-design` |
| `SYSTEM-PAGE.md` | `architecture` |

## Install only this department

In Claude Code:

```
/plugin install csa-software --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
