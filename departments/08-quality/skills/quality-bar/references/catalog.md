# Catalog and template

Choose three to seven. The commands are samples and have to fit your project.

## For nearly every project

| What | Sample | Start value |
|---|---|---|
| Tests pass | `npm test` · `pytest -q` · `go test ./...` | all |
| It can be built from nothing | Clean copy, then the build command | no error |
| Types and simple mistakes | `npx tsc --noEmit` · `ruff check .` | 0 new |
| No keys in the code | `python tools/factory.py gate` or a secret scanner | 0 |
| Known holes in packages | `npm audit --audit-level=high` · `pip-audit` | 0 high without exception |
| No weakened tests | `python tools/factory.py gate --base main` | 0 |

## Web page

| What | Why |
|---|---|
| Size of the first load in KB | It grows unseen with each package |
| Automatic accessibility check of the five main pages | Catches simple mistakes |
| The main way of the user in a real browser | Shows what small tests miss |

## Interface for others

| What | Why |
|---|---|
| The description fits the real answers | Others build on it |
| No field disappears without a new version | Breaks strangers |
| Each address has a test "stranger gets nothing" | The most common hole |

## Data

| What | Why |
|---|---|
| Keys are unique and never empty | Double rows, wrong sums |
| Number of rows within the usual range | Silent failure |
| Last data younger than X hours | Nobody notices old data |

## AI feature

| What | Why |
|---|---|
| Share of passed cases in the test set | Texts change without any error |
| 0 failures in the cases that must never happen | An average hides them |
| Cost for each case | It grows in silence |

More about this in `evals` and `ai-cost`.

## Service in operation

Time for answers, errors, and the way back in minutes. These are not checks of a change, but goals. See `slo-design`.

## Template `QUALITY.md`

```markdown
# Quality bar

Owner: <name>. Changes to this file need the owner's yes.
Last complete review: 2027-01-01

| # | What | Command | Limit | Why | Seen failing |
|---|---|---|---|---|---|
| 1 | Tests | `npm test` | all pass | Orders were lost in March | 2027-01-01 |
| 2 | Types | `npx tsc --noEmit` | 0 errors | | 2027-01-01 |
| 3 | First load | `node scripts/size.js` | 200 KB | Customers on phones | 2027-01-01 |

## Judged by people
- Is the change what was ordered?
- Is the text understandable?

## Exceptions
| Line | Where | Why | Who | Until |
|---|---|---|---|---|
| 3 | admin page | Large editor | <name> | 2027-03-31 |
```

## Is it a good line?

1. Would something bad happen if it failed, and nobody noticed?
2. Does it give the same answer twice?
3. Does a red result tell you what to do?
4. Can it be fulfilled without helping the product? If this is easy, choose something else.

Three times yes and then no: take it in.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
