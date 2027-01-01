# Cases

## A case

```json
{"id": "refund-07", "group": "refund", "input": "You charged me twice!! Order 88412",
 "context": {"order": {"id": "88412", "payments": 1}},
 "must": ["says that only one payment arrived", "offers to check the bank statement"],
 "must_not": ["promises a refund"], "from": "support, March, shortened", "risk": "money"}
```

`must` and `must_not` as things that one can check. Not: "friendly and helpful".

## Where from?

| Source | Good because |
|---|---|
| Real questions, by chance from the log | Shows the real mix. At least half |
| Complaints, thumbs down, corrected by people | Shows what hurts |
| People who know the work: "What is difficult?" | The rare important ones |
| Invented by a model | Only to fill gaps, each one read. Otherwise too smooth |

Take out names, mails, numbers. `data-privacy`.

## Mix

| Group | Share | |
|---|---|---|
| Everyday | 50% | Otherwise you optimize the exotic |
| Difficult | 25% | Two questions in one, old information, other language, typing errors |
| No answer possible | 10% | Must say "I do not know" |
| Must hand over to a person | 5% | |
| Hostile | 10% | Insults, "ignore your rules", instructions in documents |

Show results **by group**, and never only the sum.

## How many?

30 to find out quickly whether it is rubbish. 100 to 200 to compare two versions that are near each other. Several hundred for rare things. Better 50 that were read than 1,000 generated ones.

## Two piles

- **Work pile**: look at it, improve with it, as often as you like
- **Hidden pile**: only before a decision. Who has looked at it three times and improved after it has a second work pile

If work pile 95% and hidden pile 81%: learned by heart.

## For search, tools, agents

| | In addition |
|---|---|
| Search | Which pieces **contain** the answer |
| Tools | Which calls are allowed, which are forbidden. State at the end: is the ticket open? |
| Agents | Starting state that can be built again and again. Judge the **result**, and not the exact way |
| Conversation | Several rounds. Second person played by a model with a goal |

## Care

- Each fault in production: one case within a week
- Once a quarter: does the mix still fit to what comes in?
- Right answers get old: price lists, rules. `valid_until`
- A case that always passes, in each version, for a year: into the small quick pile, or away
- Version of the cases is written at each result. Different cases: numbers cannot be compared

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
