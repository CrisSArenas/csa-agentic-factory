# Review loop

Improves a change until an independent reviewer has no serious problem left.

## Use it when

- Your branch is finished, and you want it checked hard before people look at it
- An agent built it, and nobody has read it yet
- The change touches money, rights or personal data. Then **before** the human review, not instead of it

## Run it

```
factory run review --base main --goal "Customers can download their own invoices, and nobody else's"
```

The goal is the most important part. Write it so that it can be wrong. "Improve invoices" gives you opinions. The sentence above gives you a check of rights.

## One round

1. The tool runs the checks on your branch.
2. A reviewer who can only read compares the change with the goal.
3. If it does not pass, a builder gets the exact problems and repairs them.
4. A new reviewer looks again, without knowing the earlier opinion.

## It stops when

The review passes, the same problem comes back three times, or a limit is reached.

## An example

```
round 1  not passed   download.ts:31  the order is loaded by its number alone. A customer sees foreign invoices
round 2  not passed   no test for a foreign customer
round 3  passed       3 files read, 14 tests green. Not checked: very old invoices without a PDF
```

*Made up.* The last line is the one you should read twice.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| Passed in the first round, for 600 lines | Too much at once | Cut the change, review the parts |
| The reviewers contradict each other | The goal can be read in two ways | Decide, and write it into the goal |
| It argues about names and style | No rules for that | A formatter and a linter. Taste does not block |
| The same problem comes back | The builder repairs the sign | Look at it yourself. Is the design the reason? |
| No clear verdict | The reviewer could not tell | It counts as "not passed". Ask what is missing |

## Good to know

- Write what must **not** change as well.
- This does not replace a person for changes that cannot be undone.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
