# MLOps failures: sign, cause, proof, repair

## A. Too good to be true

0.99 on the first day? Something knows the answer.

| Leak | How to find it |
|---|---|
| A column that is filled only afterwards (`closed_by`, `refund_date`) | The most important feature. Ask somebody who enters the data |
| Same customer in learning and test | Split by customer |
| Random split at data with time | Split by date |
| Scaling or filling calculated over everything | Inside of the pipeline, only from the learning part |
| Doubles | Count them over the border |
| Chosen on the test part: 200 trials, best taken | A last part that nobody has seen |

## B. Good in the notebook, bad in real life

1. The features are calculated in another way. Compare 1,000 rows, column by column. Here it mostly is: time zone, empty becomes 0, other rounding, one day later.
2. In training, data were **complete**. In real life, some come a day later. Take only what is there at this hour.
3. Other people: learned on customers who stayed, used for all.
4. The model changes the world: who gets a voucher does not leave. And the next training learns from that.

## C. It got worse

| Look | |
|---|---|
| Since when? A step: data or code. A slope: the world | |
| Input: a column empty, a new value, other unit | The most frequent one. Ask the team before you |
| Share of "yes" has changed? | |
| Truth: has its definition changed? | "Active customer" since June means something else |
| Is the old way worse too? | Then it is the world, and not the model |

First measure: back to the one before, or to the rule without a model. Then search.

## D. Drift alarm each day

With a million rows, each tiny difference is "significant". Limits for the **size** of the change (for example PSI above 0.2), only the ten most important features, and together with the output. Nothing follows from an alarm? Delete it.

## E. Cannot be made again

Different numbers with the same code: data has no version, libraries not fixed, order without sorting, random number, several threads or the card. Goal: the same to the third digit. Write down what you accept.

## F. Training breaks

- Out of memory: read in parts, or only the columns.
- After 9 hours, and everything gone: save in between, and **try** to go on.
- Ten runs at the same time eat the budget: limit for a day.

## G. Release

- Model of version 3 with the code for features of version 2. Both belong into **one** package.
- `pickle` from somewhere: can run code. Own store, checksum, or a form without code (ONNX, the model's own format).
- Going back is not possible, because the old one needs a column that was deleted.

## H. Nobody uses it

The results lie in a table. The people in sales have their own list. So ask in step 1: who does what with it, in which program, on which day? And look after a month: in how many cases did they follow it, and if not, why?

## I. Groups

Overall better, and worse for one group. The average hides it. So the gate has groups. If you may not store a feature (origin, for example), ask the responsible person how to check for it. Not checking is no solution.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
