# Arena

Several agents solve the same problem in separate copies. A judge chooses the best one, and good ideas from the others are added.

```
            +-> solution 1 --+
problem ----+-> solution 2 --+-> judge -> best one + good ideas -> check
            +-> solution 3 --+
```

## Use it when

- There is no obvious best way
- The choice matters for a long time, such as a design, an algorithm or an important screen
- You can say beforehand how you would recognize the best one

Not for daily work, and not when the real question is "what do we want?". Then `interview`.

## Say this to begin

```
Use the arena orchestrator. Problem: WHAT. Three solutions, each in its own copy:
one as simple as possible, one as quick as possible, one that is easiest to change later.
Winning rules, in this order: 1. ... 2. ... 3. ... Do not show them to the builders.
A fresh agent judges, without knowing who made what. Show me the table before you take the winner.
```

## How to run it

1. Write the rules for winning before anyone starts. Do not show them to the builders.
2. Give each builder the same goal and a different direction.
3. Everyone works in a separate copy.
4. Run the same checks on all solutions. Remove the ones that fail.
5. Let a fresh agent judge with your rules. Hide who made what.
6. Take the winner. Add single good ideas from the others by hand.
7. Run all the checks again. The mix is a new solution.

## An example

Three versions of a search for a shop with a million articles:

| | SQL with an index | Search library | Separate service |
|---|---|---|---|
| Right articles in the first 5, of 60 questions | 41 | 55 | 57 |
| Slowest 5 percent | 90 ms | 40 ms | 35 ms |
| New things to run | none | none | one |
| Lines of code | 60 | 210 | 480 |

The rules said: right answers first, then effort to run. So the library won, although the service was a little better. From the first one came the idea to answer article numbers directly. *Made up.*

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| All three look alike | The same model, the same brief | Give really different directions, or forbid the obvious way to one of them |
| The judge likes the longest one | Long looks careful | Numbers first, then reading. Count length as a cost |
| The winner has everything from everyone | Mixed without need | At most two ideas from the others, each with a reason |
| Nobody can decide | The rules came afterwards | Stop. Write the rules, let a fresh judge look |

It costs as many times more as there are builders. Two are often enough.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
