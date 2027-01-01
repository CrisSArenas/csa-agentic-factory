# In which order?

## Largest suspicion first

Collect ideas, estimate for each: how much could it bring, how sure, how much work? Begin with what brings much and costs little. From experience, in this order:

1. Data and cases: wrong, double, missing
2. The task: clearer, smaller
3. What goes in: pieces, context, features
4. Method, model
5. Settings

Most begin with 5.

## Read before each trial

20 mistakes of the present version, in groups. Each trial must name a group: "helps against group 2, 31% of the mistakes". An idea that fits to no group comes later. And it gives the upper limit: if group 2 disappears completely, +6 points.

## Take away

Everything is in there, and it works? Take away one part at a time. What does not hurt goes. With five parts: five runs, and often only two carry it all.

## Two things that could hang together

| | Without B | With B |
|---|---|---|
| Without A | 71% | 74% |
| With A | 73% | 83% |

One after the other you would have seen +2 and +3, and thrown both away. Together +12. Do it if there is a reason (longer pieces and re-ranking), and not for everything.

## Searching settings

| Way | When |
|---|---|
| By hand, factor 2 to 3 | Two settings, cheap |
| By chance within limits | More than two. Better than a grid: each run tests a new value of each setting |
| Clever search, early stop of bad ones (Optuna, Ray Tune) | Many, long runs |

Learning rate and sizes in factors (1e-5, 3e-5, 1e-4), and not in equal steps. Is the best at the edge? Then look further.

With 50 trials the best one looks better than it is. Hidden pile, once.

## Small first

10% of the data, short training, 30 cases. Bad ones fall out. But: check once whether small and large have the same order.

## Budget

```
Series "re-ranking": at most 12 runs, 60 in money, until Friday.
Stop if: +5 reached, or 3 runs in a row below +1.
```

Written before. Otherwise the answer is always "one more".

## Parallel

Several runs at once: all against the **same** baseline, and afterwards a run with the winners together. What helps alone does not always help together.

## When is it finished?

Compare what could still come with what it costs. From 91 to 93 in three weeks? Perhaps the next task is worth more.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
