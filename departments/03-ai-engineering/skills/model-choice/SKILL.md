---
name: model-choice
description: "Chooses an AI model by hard rules and your own cases: where data may go, quality limit, waiting time, price for a finished result, and a plan for the day the model is retired. Use for a new AI feature, a new model release, a rising bill, comparing providers or open models, deciding between one strong and several small models, or when a model will be switched off."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Model choice

The question is not which model is the best. It is: which is the **cheapest that passes your limit**, and may see your data? Public rankings answer another question with other tasks. And the choice holds for half a year, mostly less. So the important result is not the name. It is the set of cases and the one setting with which you can repeat the choice in an afternoon.

## When to use

- New feature with AI
- A new model is out, shall we change?
- The bill, or the waiting, is too much
- Provider, cloud or own machine?
- "Model X will be switched off in March"

Running own models: `open-models`, `model-serving`. Calling: `claude-apps`, `openai-apps`, `cloud-ai-services`. Measuring: `evals`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Looking up, trying with invented data | Real data to a new provider |
| | New contract, new account, runs with noticeable costs |

Names, prices, limits change each month. **Never from memory**: look them up in the documentation of the provider, and write the date beside it.

## Steps

### 1. Does it need a model?

Rule, search, table, small classifier? If 20 lines of code are right in 97%, take those.

### 2. Hard rules

Each one is yes or no. Who fails is out:

- Where may data go, how long are they kept, are they used for training?
- Kinds: pictures, sound, languages, length
- Longest wait
- License, for open ones
- Contract and cloud that exist already

### 3. Limit for quality

On your own cases, decided before: "90%, and no wrong promise." `evals`.

### 4. Three candidates

One strong, one middle, one small. From one or two providers. Not ten.

### 5. Same conditions

The same cases, three repeats. Prompt: simple and the same for all. Then an hour of adapting for each: otherwise the one wins for which the prompt was written.

### 6. Price for a finished result

Input, output, **thinking**, repeats, corrections by people. Calculating: [compare](references/compare.md).

### 7. Time

To the first word, and to the end. Middle and 95 of 100, at your time of day, with your length.

### 8. First turn the knobs

Strong model with little effort against small one with much. Often one model with two settings is simpler than two models.

### 9. Choose, and write it down

Table, decision, reason, "look again if".

### 10. Be able to change

Name in **one** setting. Date of retirement in the calendar. Second choice tried, for outages. [Changing](references/change.md).

## Done when

- At least two models were compared with **your** cases, with numbers
- Price is given for a finished result, not for a million tokens
- Changing = one setting and one run of the cases
- The source and date for price and limits are there

## Common mistakes

- Chosen by a ranking, or because it is new.
- Strongest for everything, "to be safe". Or cheapest, and people correct by hand.
- Price per token compared, but one writes three times as much.
- Name of the model in twenty files.
- Name that always points to the newest: behavior changes on a Tuesday.

## Files

| Open | When |
|---|---|
| [references/compare.md](references/compare.md) | Table, price, time, several models |
| [references/change.md](references/change.md) | New version, retirement, second provider |
| [references/failures.md](references/failures.md) | The choice was wrong |
| [references/example.md](references/example.md) | Reading 30,000 invoices a month |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
