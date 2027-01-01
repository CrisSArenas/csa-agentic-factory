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
| Somebody waits and reads | First word below 1 to 2 s, then stream |
| Program waits | Until the end, 95 of 100 |
| Nobody waits | Batch, mostly about half the price |

## Table

| | A | B | C |
|---|---|---|---|
| Hard rules | ok | ok | no: data leaves the EU |
| Right (180 cases) | 91% | 88% | |
| Worst group | 85% | 71% | |
| Bad ones (promise) | 0 | 2 | |
| Price for each result | | | |
| p50 / p95 | | | |
| Ends on | | | |

Differences below about 5 points at 180 cases are luck. Then price and time decide.

## Several models?

| Form | Fits if | Trap |
|---|---|---|
| By kind of task: a fixed rule in code | Kinds are clearly different | Simple, good |
| First small, if unsure then strong | One can **recognize** unsure: check by code fails | A model that says "I am sure" is no check |
| A model chooses the model | Seldom | One more thing that errs |
| Strong plans, small ones work | Large tasks with many equal parts | Handover loses knowledge |

Each further model: own prompts, own cases, own cache, own retirement. Only if the gain is clearly larger.

## Size and effort

Many models have a setting for how much they think. Try for each candidate two levels. The same model with less effort keeps prompt and cache: simplest way to save.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
