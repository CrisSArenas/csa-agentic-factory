# Comparing

Checked on 2027-01-01. Current names, prices and limits: [Claude models](https://platform.claude.com/docs/en/about-claude/models/overview), [OpenAI models](https://developers.openai.com/api/docs/models), [Gemini models](https://ai.google.dev/gemini-api/docs/models). Look there each time, also if you believe that you know it.

## Price for a result

```
price of a call  = input / 1M x price in + (answer + thinking) / 1M x price out
price of a result = (all calls, also failed ones and repeats + minutes of people x rate) / results that are right
```

| | Small | Strong |
|---|---|---|
| Call | 0.002 | 0.020 |
| Right | 86% | 97% |
| Wrong one costs (2 min of a person at 30 an hour) | 1.00 | 1.00 |
| 1,000 cases: calls | 2 | 20 |
| 1,000 cases: corrections | 140 | 30 |
| Together | 142 | **50** |

The "ten times more expensive" one costs a third. But if nobody has to correct (suggestions, tags), the small one wins.

## Count tokens, do not estimate

Each family counts differently. The same text can be a third more at another provider, or at the next version of the same one. Count with **its** counter, with your texts, in your language.

## Time

| | Look at |
|---|---|
| Someone waits and reads | First word below 1 to 2 s, then stream |
| Program waits | Until the end, 95 of 100 |
| Nobody waits | Batch, mostly about half the price |

## Table

| | A | B | C |
|---|---|---|---|
| Hard rules | ok | ok | no: data leaves the EU |
| Right (180 cases) | 91% | 88% | not tried |
| Worst group | 85% | 71% | not tried |
| Bad ones (promise) | 0 | 2 | not tried |
| Price for each result | 0.9 cents | 0.4 cents | not tried |
| p50 / p95 | 2.1 / 5.8 s | 1.2 / 3.0 s | not tried |
| Ends on | No date known | 30 June | not looked up |

Differences below about 5 points at 180 cases are luck. Then price and time decide.

## Several models?

| Form | Fits if | Trap |
|---|---|---|
| By kind of task: a fixed rule in code | Kinds are clearly different | Simple, good |
| First small, if unsure then strong | You can **recognize** unsure: check by code fails | A model that says "I am sure" is no check |
| A model chooses the model | Seldom | One more thing that errs |
| Strong plans, small ones work | Large tasks with many equal parts | Handover loses knowledge |

Each further model: own prompts, own cases, own cache, own retirement. Only if the gain is clearly larger.

## Size and effort

Many models have a setting for how much they think. Try for each candidate two levels. The same model with less effort keeps prompt and cache: simplest way to save.
