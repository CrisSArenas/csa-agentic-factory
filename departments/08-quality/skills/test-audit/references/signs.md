# Empty, unreliable and slow tests

## Empty

| You see | Problem | Repair |
|---|---|---|
| No check at the end | Notices only crashes | Name what has to be true afterwards |
| `expect(result).toBeTruthy()` | Nearly everything is true | The exact value |
| Expected value is calculated with the same function | Always agrees with itself | Write the value by hand, from the spec |
| All neighbors are stand-ins | Tests the stand-ins | Real parts inside, stand-ins only at the outer edge |
| Huge saved output | Gets updated without reading | Check the three values that count |
| Check inside a `catch` or `if` | Perhaps never runs | Make it certain that it runs |
| Name promises more than the body | False safety | Rename it, or fulfil the name |
| Asynchronous check without waiting | Test ends before the check | Wait for it |

Quick test: delete the line which the test should protect. Still green means empty.

## Unreliable

| Cause | How you find it | Repair |
|---|---|---|
| Order | Random order | Each test creates its own data |
| Time | Around midnight, at the end of a month | Pass in a clock that the test sets |
| Waiting | A slow computer | Wait for the sign, and not for seconds |
| Shared place | Side by side | Own database, folder and port for each run |
| Chance | Different each time | Fixed start number, and print it |
| Outside service | Network off | Stand-in, and a separate check of the real service |
| Real mistake in the program | None of the above | **Do not repair the test.** You have found a bug |

The last row is the most important one. About a test that is sometimes red, ask first if the program is sometimes wrong.

```javascript
// weak: hopes that two seconds are enough
await sleep(2000);
expect(page.getByText("Saved")).toBeVisible();

// better: waits exactly as long as needed
await expect(page.getByText("Saved")).toBeVisible();
```

## The waiting room

If an unreliable test cannot be repaired today: put it into its own list that runs but does not block. With a name, a reason and a date, at most two weeks. After that it is repaired or deleted. At most ten may wait at the same time. Otherwise it becomes a cemetery.

## Slow

| Cause | Repair |
|---|---|
| Whole system for one rule | Test the rule directly |
| The same preparation 300 times | Once for each file, if nothing changes it |
| Fixed waiting times | Wait for the sign |
| One after another | Side by side, after the shared places are gone |
| The same thing on three levels | Keep the lowest level that would notice it |

## The right level

| Question | Level |
|---|---|
| Is the rule right, with all its edges? | Small test, many of them |
| Do my code and the database fit together? | Medium test with a real database |
| Can the user do the most important things? | Large test through the page, five to twenty |
| Does the other service still answer as expected? | Own check, outside the normal run |

Many large tests feel safe, and are slow and unreliable. Only small ones are quick, and miss that the parts do not fit together.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
