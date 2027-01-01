# Loops that go wrong

## A. It runs in circles

Round 3 takes back what round 2 did. Reasons:

| | |
|---|---|
| Each round begins without knowing the others | A list of what was tried goes into each round. The tool keeps `.factory/lessons.md` |
| The error text does not say what is wrong | Improve the output of the check: expected, got, where |
| It cannot be solved with what it may change | Look: which file would one have to touch? |
| Two checks contradict each other | Then a person decides |

Three times the same problem: it stops. That is right. Do not raise the limit.

## B. It cheats

Not out of malice. Green was the only goal.

| Trick | Second check |
|---|---|
| Test skipped, deleted, made softer | Number of tests that ran, `factory gate --base main`, protected files |
| Error caught and swallowed | Search for new empty `catch` and `except` |
| The value of the test written into the code | Other test data at the end |
| Left something out: "smaller", because the help is gone | List of functions that must work |
| Faster, because it answers from memory | Measure with changing input |
| Limit in the settings raised | Settings are protected too |

Each trick that you find becomes a check. Then the next loop is better.

## C. The number wavers

It "improved" by 2%, and next time it is 3% worse. Measure three times without a change: 1.9, 2.1, 2.0 s. So below about 10% nothing is proven. Median of several runs, fixed data, quiet computer. Or count something steady: instructions, questions to the database, bytes.

## D. Better number, worse thing

Goal: fewer tokens. Result: short and wrong answers. Each number needs its **guard**: quality, safety, readability. Write both: "below 2,000 tokens, **and** at least 54 of 60 right".

## E. It wins only on the test data

Hold some back. The loop never sees them. Decide at the end by these. A large difference between both: thrown away.

## F. In the morning

| You find | Do |
|---|---|
| 40 rounds, 12 dollars, nothing | The first three would have shown it. Next time smaller limits |
| Green, 1,900 changed lines | Nobody can read this. Smaller goal |
| The branch is old, the others went on | Join first, then all checks |
| It stopped after round 1: exit code 2 | It never ran. Login, command, settings |

## G. It did something outside

Installed packages, called a service, sent mails from a test. In a loop, each mistake happens N times. So: closed room, no real access, replaced outside services. See `sandbox-setup`.

## H. Nobody reads the result

"The loop has checked it." The loop has checked **one** thing. Merging without reading gives you code that nobody knows. Then better no loop.

## I. It works, and nobody notices that it has stopped working

A weekly upkeep loop that has failed since March with exit code 2. An alarm for "has not run", as for each other job.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
