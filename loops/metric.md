# Metric loop

Tries one idea, measures it, and keeps it only when the number gets better.

## Use it when

- One number shows success: speed, size, cost, share of right answers, time of the tests
- Measuring takes minutes, not hours
- You would accept a change **because** of this number

## Run it

```
factory run metric --metric "node scripts/size.js" --better lower --target 200 --rounds 10 --protect "scripts/*"
```

The command must print the number last.

| You want | Metric | Protect | Second check |
|---|---|---|---|
| A smaller package | Size of the build in kB | The script | All tests, and the page still opens |
| Quicker tests | Seconds, middle of three runs | The test list | The **number** of tests is the same |
| Better answers from a prompt | Share of right cases | Cases and grader | A hidden set of cases, measured by you at the end |
| A cheaper query | Bytes read | The query's expected result | Same rows, same sums |

## One round

1. An agent reads the results so far and makes one new change.
2. The tool checks that no protected file, test or secret rule was broken.
3. It runs the project checks, then measures.
4. Better: save it. Not better: undo it.
5. It writes a line in `results.tsv`, also for ideas that failed.

## It stops when

The target is reached, several tries in a row bring nothing (`--patience`), or a limit is reached.

## Before you start: measure three times

Change nothing, and measure three times. Is it 203, 198, 207? Then every improvement below ten is noise. Let your command measure several times and print the middle value.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| A wonderful number after one round | It found a way around the measure | Read the change. Protect what it used, and add a second check |
| No progress after three tries | The easy things are done | Look at where the rest goes: `performance`. Perhaps the target needs another design |
| Better here, not with real data | The measure was too small | Real sizes, or a hidden set |
| The number jumps | Other programs, network, chance | Middle of several runs, a quiet computer |
| 400 new lines for 2 percent | Nobody asked what it costs | Throw it away. A tiny gain with much new code is a loss |

## Good to know

- A number that can be changed will be changed. Protect the files used for measuring.
- The list of failed ideas is worth money. The next person will not try them again.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
