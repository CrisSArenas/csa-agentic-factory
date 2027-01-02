# Playbook: new feature

**Result:** the feature works, is tested, and did not break anything.

## Say this to begin

```
Use the new-feature playbook. WHO should be able to WHAT, because WHY (with a number if you have one).
Not included: WHAT WE LEAVE OUT.
Show me the plan before you change code.
```

With the tool, for work that several agents can share:

```
python .factory/factory.py run goal "Customers can download their invoices"
```

It plans, writes the tasks on the board, and stops, so that you can read them.

## The steps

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

## Where you are needed

Three times: you agree to the spec (step 2), you look at the plan (step 3), and you say yes to merging (step 10). If you have only five minutes, read the lines "not included" and "what must not change". Most surprises hide there.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| The change touches 40 files | Tidying up was mixed in | Cut it: first the feature, the cleaning as a separate change |
| Two agents overwrite each other | The same file in two tasks | `divide-work`: one owner for each file, and agree on the form first |
| Tests are green, and the feature does not work | The tests check the parts, nobody tried the whole | Step 6, in a real browser, with real data |
| Review finds the same kind of mistake again | It is a habit, not a slip | `learn`: one automatic check instead of another comment |
| "Almost finished" for three days | The check was never clear | Ask: which command shows that it is done? |
| The old behavior changed a little | No one wrote down what must stay | Add a test for the old behavior first |

## An example

> "Customers can download their invoice as a PDF. Support gets 140 requests a month for it. Not included: invoices before 2024, sending by mail."

Spec with six checks, one of them: a customer asks for a foreign invoice and gets "not found". Three tasks: create the file, the download with the check of rights, the button. Two agents at the same time, because the first two share no files. Security review, because invoices are personal. One afternoon later: merged, and the help page has one new sentence.

*The example is made up.*

## What you have at the end

A merged change, tests that were red before, docs that fit, and one line for each promise of the spec: met, with its proof.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
