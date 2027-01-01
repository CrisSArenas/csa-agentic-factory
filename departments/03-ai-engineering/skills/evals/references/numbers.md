# Numbers without deceiving yourself

## How exact is a share?

Rough 95% range for a share near 80 to 90%:

| Cases | Range |
|---|---|
| 30 | plus or minus 13 points |
| 100 | 7 |
| 200 | 5 |
| 1,000 | 2.3 |

84% of 100 cases: really somewhere between 76 and 90. So "86 instead of 84" says nothing.

Three repeats of the same case are **not** three cases. They show how shaky it is. For the range count cases.

## Two versions: case by case

Same cases, both versions. Only the ones that **differ** count:

| | |
|---|---|
| Better now | 14 |
| Worse now | 5 |
| Same | 131 |

Would a coin do that, 14 of 19? Calculate: about 6% in both directions. Suggestive, no proof. With 14 to 2: 0.4%. That is clear.

```
python scripts/compare_runs.py old.jsonl new.jsonl
```

It does exactly this, by group too, and lists the cases that have become worse. Lines: `{"id": "refund-07", "group": "refund", "pass": true}`, several lines with the same id = repeats.

## Many attempts

If you try 20 prompts, the best one looks good by luck. Test the winner again on the hidden pile. Only this number goes into the report.

## Rare and bad

"0 of 100 cases promised money wrongly." How sure is it? Rule of three: with 0 of n, the real rate can be up to about **3/n**. Here 3%. With 2,000 requests a day that would be up to 60 a day. For rare bad things: more cases exactly there, **and** a lock in code. An eval does not replace a guardrail.

## Averages hide

| Group | Old | New |
|---|---|---|
| Everyday (150) | 88% | 94% |
| Refund (30) | 90% | 77% |
| All (180) | 88% | 91% |

"Better", and the group with money is worse. For important groups an own limit: may not become worse.

## Also measure

Price for each case, time (middle and 95 of 100), share of refusals, length. A win of 2 points for three times the price is a decision, and no progress.

## Shaky

How many cases have different results in three runs? 5%: fine. 30%: it guesses. Then look at these first, they show where the task is unclear. Setting temperature to 0 does not make it exactly repeatable, and some new models do not take this setting at all.

## On one page

```
Question:  is prompt v7 better than v6 for support mails?
Limit:     set on 3 May: +3 points, refund not worse, 0 wrong promises
Cases:     v12, 180, hidden pile
Result:    v6 84.4%, v7 89.4%. Better 15, worse 6 (p = 0.08)
Refund:    27/30 -> 27/30. Wrong promises 0 -> 0 (real rate up to 1.7%)
Price:     0.011 -> 0.013     Time p95: 4.1 -> 4.4 s
Decision:  ...
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
