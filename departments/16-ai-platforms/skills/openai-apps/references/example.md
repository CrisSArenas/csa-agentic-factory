# Example: six weeks until it is switched off

*Made up. The arithmetic is real. The model names here are invented on purpose.*

## 1. The mail

> "Model `gpt-x-old` will be shut down on 28 February."

Today is 15 January: 44 days. Where is it used?

```
$ grep -rn "gpt-x-old" --include=*.py --include=*.ts --include=*.yaml . | wc -l
37
```

In six repositories. Plus in two settings of a tool that marketing uses, found by the list of use by key. 39.

## 2. What does it do?

| Task | Calls a month | Who notices a mistake? |
|---|---|---|
| A: Short title for tickets | 90,000 | Nobody |
| B: Take data out of orders (PDF text) | 21,000 | **Accounting, after weeks** |
| C: Draft of an answer for support | 44,000 | The person who reads it |

B is the dangerous one. Exactly there is no test.

## 3. A test for B, two days

200 orders of the last half year, with what accounting entered **by hand** as the truth. 9 fields each: 1,800 values.

| | Values right | Orders completely right |
|---|---|---|
| Old model, as it is today | 1,741 (96.7%) | 158 of 200 |
| New, middle size, same prompt | 1,709 (94.9%) | 141 |

Worse! "Then we take the large one." First look at the 91 wrong values.

| Kind | Number |
|---|---|
| Delivery date in the form 03/04: day and month exchanged | 38 |
| Net and gross exchanged | 21 |
| Article number without a zero at the front | 19 |
| Others | 13 |
| **Sum** | 91 |

The old prompt had sentences against these for the old model, 41 rules, some contradict each other. The new one follows them **more exactly**, also the wrong ones: "always write dates as MM/DD" stood in rule 7, and "DD.MM" in rule 30.

## 4. New prompt, new door

Nine rules, and three examples. And the output with a schema: `delivery_date` as a date in ISO form, `article_number` as a text with a pattern. Checks by code: net + tax = gross, article exists in the list.

| | Values right | Orders completely right |
|---|---|---|
| New, middle, new prompt, schema | 1,779 (98.8%) | 184 |
| Largest model, the same | 1,783 (99.1%) | 187 |
| Smallest, the same | 1,752 (97.3%) | 167 |

Between middle and largest: 4 values of 1,800. That may be chance. Price: four times. Middle one.

What the code finds (sum does not fit, article unknown) goes to a person: 11 of the 200, and 9 of them were really wrong. So only 7 of 200 get through with a mistake. Before: 42, and nobody knew.

## 5. A and C

A: smallest model, effort `none`. 50 compared by eye: no difference. Price: -93%.

C: two weeks, half of the support people with the new one. How much is changed before sending? Old: 34% of the words. New: 27%. Good.

## 6. Switching over

| Day | |
|---|---|
| 20 | One place for the model names in each repository. 37 places become 6 |
| 24 | A to the new one |
| 29 | B, both at the same time, compared each evening. 1,100 orders: 61 differences, 52 for the new one |
| 36 | B over, C over |
| 38 | Old model is forbidden in the settings of the projects. Who shouts? The tool of marketing |
| 44 | Shut down. Nobody noticed |

## 7. What stays

- The test set for B. Next time: one day instead of three weeks
- A job each Monday: models in the settings against the list of retirements. 90 days before: a ticket
- `store=False` came with the move. Before, nobody had asked

## What to notice

- The dangerous task was the one without a test.
- The new model was "worse", because it obeyed better.
- The check by code caught more than the larger model.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
