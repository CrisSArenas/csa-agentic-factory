# 09 Release

Gets finished work to users, watches it, and repairs it when something breaks.

| You want to | Use |
|---|---|
| Automatic checks | `ci-setup` |
| Merge or publish | `ship` |
| Release step by step | `rollout` |
| See if users are fine | `observability` |
| Handle a live problem | `incident` |
| Keep the docs true | `docs-sync` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the ship skill. Prepare the release of THIS BRANCH, and ask me before anyone can see it.

> Use the ci-setup skill. Every change should be checked automatically, in less than ten minutes.

> Use the incident skill. Since TIME, WHO cannot WHAT.

> Use the docs-sync skill. Try our quick start as a stranger, and repair what is wrong.

## The agents

| Agent | Job |
|---|---|
| `release-lead` | Decides whether a release may go out and leads it: bundles what is inside, checks proof and approvals for the exact commit, plans steps, stop values and the way back, asks the owner once with everything needed, watches the real system and closes cleanly. |
| `ci-engineer` | Builds and repairs automatic checks, builds and deployments: one command for people and CI, clean copy, read-only rights, fixed versions, a quick first answer, required checks, artifacts that are built once, and proof that a bad change is stopped. |
| `docs-writer` | Writes and repairs docs so that a new person or an agent reaches the goal alone: lists changed names, tries every command on a clean copy, removes wrong things first, keeps each fact in one place, and adds checks that keep it true. |
| `incident-responder` | Leads or supports a live failure: sizes it, limits harm before searching, keeps traces, writes the timeline, prepares honest messages, proves it is over, finds damaged data and turns the cause into a few strong improvements. |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `INCIDENT.md` | `incident` |
| `ROLLOUT-PLAN.md` | `rollout` |

## Install only this department

In Claude Code:

```
/plugin install csa-release --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
