# Is it worth it?

## What helps against what?

Read 30 mistakes of the best prompt, tick for each:

| Mistake | Helps |
|---|---|
| Did not have the information | Search, tool |
| Misunderstood the task | Prompt, examples |
| Cannot calculate, look up | Code |
| Knows it, form wanders | Structured output. Then training |
| Judges differently from our experts, although examples stand in the prompt | **Training** |
| Large one can do it, small one cannot | **Training** the small one (distillation) |
| Nobody can say what is right | Nothing. Decide |

Most ticks in the two bold lines? Go on.

## Ways before it, cheaper

Better prompt -> 20 to 50 examples in the prompt (with cache: cheap) -> examples chosen by similarity for each question -> larger model with less effort. Each one in a day.

## Calculate

```
saving a year  = calls x (price today - price after)
cost a year    = data (hours x rate) + training + running x 12 + repeating (1 to 3 times a year: half of it each time)
```

Example: 50,000 calls a month, 0.004 today, 0.001 after. Saving: 50,000 x 0.003 x 12 = 1,800 a year. Two weeks of work for the data: not worth it.

5 million a month: 180,000. Worth it.

And own running: a card that costs 2,000 a month must first be filled.

## Kinds

| | For | Needs |
|---|---|---|
| With examples (supervised) | Form, style, narrow tasks | Pairs of input and output |
| By preference (DPO and similar) | Tone, "this rather than that" | Pairs: better, worse |
| By reward (reinforcement) | Results that **code can check** | A checker that cannot be cheated, much calculating |
| Going on with reading (continued pretraining) | Very special language | Very much text. Seldom |
| Distillation | Small one imitates large one | Outputs of the large one, allowed |

Begin with the first.

## Hosted or own?

| Hosted by a provider | Own, open weights |
|---|---|
| Hours instead of days, no card | Everything visible, model belongs to you |
| Which models, how long, which price: look it up, it changes, also whether it is still offered | License, operation, updates |
| Data go to them | Data stay |

## Say no

"We want an own model" is no reason. Ask: what will somebody notice afterwards? If the answer is a number from step 1, go on.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
