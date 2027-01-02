# 08 Quality

Gives an honest second opinion before anything is called finished.

| You want to | Use |
|---|---|
| Review a change | `review-code` |
| Compare with the spec | `spec-check` |
| Know if the tests are any good | `test-audit` |
| Make it faster | `performance` |
| Make it usable for everyone | `accessibility` |
| Remove what is not needed | `simplify-code` |
| Set the minimum quality | `quality-bar` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the review-code skill for my last commit. At most five points, each with proof. What did you not check?

> Use the spec-check skill. Here is what we agreed on. Is it what was built?

> Use the skeptic agent. Try to prove that this plan is wrong: ...

> Use the test-audit skill. We have 800 tests, and customers still find the faults.

## The agents

| Agent | Job |
|---|---|
| `review-lead` | Organizes the review of a change: judges the risk, picks the right reviewers, repeats the important claims and gives one verdict of ready, ready after fixes, or not ready. |
| `performance-checker` | Measures speed, size, memory or cost honestly, finds the part that takes the most, makes one change at a time, compares results and ranges, and leaves a limit behind so that it stays fast. |
| `simplifier` | Makes working code smaller and clearer while the behavior stays exactly the same: records today's behavior, asks for the reason of strange lines, deletes before it shortens, one small green step at a time. |
| `skeptic` | Argues against a plan, decision, estimate or result on purpose: names the claim, finds the assumption that carries everything, looks for counterexamples and the cheapest test that could prove it wrong, and ends with a fair judgment. |
| `spec-reviewer` | Compares finished work with what was ordered: splits the order into numbered promises, looks for proof of each, tries the important ones, lists missing, different and extra things and lets the owner decide about them. |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `REPORT.md` | `accessibility` |
| `QUALITY.md` | `quality-bar` |

## Install only this department

In Claude Code:

```
/plugin install csa-quality --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
