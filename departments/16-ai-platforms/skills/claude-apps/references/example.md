# Example: "600,000 mails a month"

*Made up. Prices are those of 2027-01-01. The arithmetic is real.*

## 1. Do the numbers fit?

A company sorts its mails into 14 topics. "600,000 a month", says sales. Opus 5.6, one call each, effort not set. Bill: 2,900 dollars. "AI is too expensive."

Each call: 2,100 tokens of rules, 400 of mail, 102 of answer.

```
600,000 x 2,500 = 1,500 million x 4 dollars = 6,000     does not fit to 2,900
```

So one number is wrong. The log says: **241,000** calls.

```
in   241,000 x 2,500 = 602 million  x  4 = 2,410
out  241,000 x   102 =  24.6 million x 20 =   492
                                            2,902       fits
```

Only now we go on. Saving on a wrong number is guessing.

## 2. First a test

300 mails, sorted by two people from support. They agree in 281. About the other 19 they had to talk. This is the top of what one can expect: 94%.

| | Right |
|---|---|
| Today | 91.7% |

## 3. Free things first

**Cache.** `cache_control` at the system text. Second call: `cache_read_input_tokens: 0`. Why? At the top: `Today is {now}`. Nobody needs it. Out. Now: 2,100.

Reading for Opus 5.6: 0.20 for a million.

```
2,100 from the cache: 506 million x 0.20 = 101
  400 new:            96.4 million x 4    = 386
  out                                       492
                                            979
```

From 2,902 to 979, and not one answer is different.

**Batch.** Must a mail be sorted within a second? No: 30 minutes are fine for 80% of them. Half price for those. We write this down for later.

## 4. Smaller model

| Model, effort | Right of 300 | A month |
|---|---|---|
| Opus 5.6, medium (until now) | 91.7% | 979 |
| Opus 5.6, low | 92.0% | 760 |
| Sonnet 5.6, low | 91.0% | 380 |
| Haiku 5.5, medium | 88.3% | 26 |
| Haiku 5.5, medium, better examples | 90.7% | 27 |

300 examples: a difference of one percent is 3 mails. That is chance. Between 92.0 and 90.7 there is no proven difference. Between 92.0 and 88.3 probably.

What goes wrong at Haiku? 28 of 300. 11 of them are "termination", sorted as "question". That is expensive: a termination has a deadline.

## 5. The mixture

Haiku says how sure it is? Not reliable. Better a **rule**: everything in which Haiku finds "termination", "lawyer", or nothing that fits, goes to Opus. In the test: 14% of the mails.

| | |
|---|---|
| Haiku for all | 27 |
| Opus low for 14% | 760 x 0.14 = 106 |
| **Sum** | 133 |

Right: 92.3%. Terminations: 41 of 41.

## 6. Live

Two weeks beside the old one. 3.1% different answers. Looked at 200 of them: new one right 104, old one right 71, both strange 25.

Then switched over. First bill: **171**, and not 133. Why? 19% go to Opus, and not 14: real mails are wilder than the 300. Accepted.

2,902 -> 171.

## 7. What stays

- Each call: version of the prompt, model, tokens, cache, `stop_reason`
- Alarm: share to Opus above 25%, or cache below 80%
- Each month, 50 random mails are looked at by support
- A new model: run the 300, an hour of work

## What to notice

- The first number was wrong. First check, then save.
- The largest step cost nothing and changed no answer.
- The test decided about the model, and not a feeling.
- The mistakes were not equal: one termination weighs more than ten questions.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
