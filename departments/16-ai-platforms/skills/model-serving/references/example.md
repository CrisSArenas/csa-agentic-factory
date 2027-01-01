# Example: 50 users, one card, 19 seconds

*Made up. The arithmetic is real.*

## 1. The complaint

An inner assistant for contracts. 24 billion parameters in 16 bit, one card with 80 GB, vLLM. "With five people it was great. Since all 50 have it, one waits 20 seconds, and sometimes the text stops in the middle and begins again."

Proposal: a second card, 1,900 a month.

## 2. Four numbers, at 10:30

| | |
|---|---|
| Running | 9 |
| Waiting | 14 |
| Memory for conversations | **99%** |
| Thrown out in the last hour | 212 |
| Use of the card | 97%. "So it is full" |

It is full of **memory**, and not of work. Only 9 run at the same time.

## 3. Why only 9?

```
weights:     24 x 2 = 48 GB
room:        80 x 0.9 - 48 - 2 = 22 GB
each token:  0.164 MB   ->  134,000 tokens in total
```

What do they send? Average from the log: 14,900 tokens. 134,000 / 14,900 = **9**. Fits exactly.

14,900? The contract has 6,000. The rest: 8,900 tokens of rules and examples, **the same for all**. And the prefix cache? Hits: 2%. Although 60% of each request is equal!

First line of the prompt: `Date: 2026-05-04 10:31:07. User: m.weber`. So nothing after it is equal.

## 4. Three changes, one after the other

Measured with 500 real requests, without names, 25 users at the same time.

| | At the same time | First word p95 | Thrown out | Tokens a second, each |
|---|---|---|---|---|
| Before | 9 | 19.4 s | many | 11 |
| 1. Date and name to the **end** | 21 | 4.1 s | some | 14 |
| 2. FP8 instead of 16 bit | 25 (no one waits) | 1.3 s | 0 | 22 |
| 3. `max-model-len` 131,072 -> 32,768 | 25 | 1.3 s | 0 | 22 |

Why does 1 help so much? The equal 8,900 are stored **once** for all. 134,000 - 8,900 = 125,000 / 6,000 = 21. Fits.

2: weights 24 instead of 48. Room 46 GB = 280,000 tokens. 271,000 / 6,000 = 45 users.

3 changes nothing in the numbers. But one single contract with 120,000 tokens can no longer stop everybody. It gets a clear message, and its own way at night.

## 5. Does it still think well?

FP8: the 60 tasks of the test again. 16 bit: 51 good. FP8: 51, two others. Accepted by the lawyers.

## 6. How far does it go?

| Users at the same time | First word p95 | Each |
|---|---|---|
| 25 | 1.3 s | 22 |
| 40 | 2.2 s | 15 |
| 55 | 6.9 s, the bend | 11 |

Limit set to 40. Number 41 waits, and sees it: "3 in front of you". In four weeks: 31 at most.

The second card was not ordered. But: **one** card is no reserve. If it dies, the gateway sends to the same model at a provider, after a yes of the person for data protection, and only for contracts that are not marked as secret. Tried on a Tuesday: 40 seconds until it goes on.

## What to notice

- "97% busy" looked like too little power. It was a date in the first line.
- The calculation explained the 9 exactly. Then one knows that one has understood it.
- Each change alone, with the same 500 requests.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
