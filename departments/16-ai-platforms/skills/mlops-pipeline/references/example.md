# Example: milk

*Made up. The arithmetic is real.*

## 1. The problem

60 small shops order fresh things each evening. Too much: thrown away. Too little: empty shelf. A data scientist has a notebook: "93% right!" Nobody uses it since five months.

## 2. What is decided?

How many boxes of milk does shop 12 order tonight for tomorrow? Too much costs 0.60 for a litre (thrown away). Too little costs 0.35 (not sold, and annoyed people).

The old way: the boss orders as much as on the same weekday last week, plus a feeling.

## 3. What were the 93%?

| | |
|---|---|
| Measured | "Within 20%" of the sales |
| Split | At random. Tuesday in learning, Wednesday in test |
| Inputs | Among others `waste_kg` of the **same** day |

The last one is known only in the evening after. Without it, and split by time:

| | Average error, litres |
|---|---|
| Same weekday last week (simple mark) | 14.2 |
| Notebook, repaired | **14.9** |

Worse than the simplest rule. That is why five months were not lost: nobody had used it.

## 4. Once more, simple

LightGBM, for shop, product, day. Inputs that are there at 17:00: sales of the last 28 days until **yesterday**, weekday, holiday, school holidays, weather forecast (the forecast, and not the real weather!), price action.

| Model | Error |
|---|---|
| Mark | 14.2 |
| New | 10.1 |
| New, weather left out | 10.3 |

Weather brings 0.2 and costs a contract. Left out.

The goal is not the middle: too much costs more than too little. Best share: 0.35 / (0.35 + 0.60) = 0.37. So not the middle value, but the 37% point is ordered. That are 2 to 6 litres less than "expected".

## 5. The pipeline, two weeks

- 16:00: sales are loaded. Check: all 60 shops there, no negative numbers
- 16:20: forecast, 9,000 rows, 40 seconds. Into a table with date, version of model and data
- 16:30: proposal stands in the order program. The boss may **change** it
- Monday: training of the last 24 months, gate: better than last week's on the last 4 weeks, no shop worse by more than 15%

No feature store, no live service, no cluster. One container, and the scheduler that was there.

## 6. Three weeks silent

| | Thrown away | Empty shelf, hours |
|---|---|---|
| Real orders | 31% | 210 |
| Proposal would have | 13% | 190 |

Two shops worse: both at schools. In the holidays, they sell a quarter. School holidays were in the data, but for the **wrong federal state**. Repaired.

## 7. Live, 20 shops, then all

| | Before | After 3 months |
|---|---|---|
| Thrown away | 31% | 12% |
| Hours with empty shelf | 210 | 175 |
| Bosses change the proposal | | 22%, in the first month 60% |
| Saving each month | | 9,400 |

What about the 22%? In 60% of these cases, the boss was **right**: he knew of a festival, a building site. Now there is a field "something special tomorrow?".

## 8. A Tuesday in autumn

Alarm 16:05: shop 41 sells 0 litres of everything since yesterday. The model would order 0. The check stops this shop, and takes last week. Cause: new cash register, other number. Found before one box was missing.

## What to notice

- The 93% were a question of measuring, and not a good model.
- The simplest rule is the mark. It was not beaten at first.
- Costs made the decision, and not the middle.
- The check in front of the model has saved more days than the model itself.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
