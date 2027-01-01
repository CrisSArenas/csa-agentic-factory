# Example: an agent for 9,300 a month

*Made up, also the prices. The arithmetic is real.*

## 1. State

An agent checks orders of a wholesaler: reads, asks 3 systems, writes a proposal. 620 runs a day, 22 days. Bill: 9,300 a month. 9,300 / 13,640 runs = 0.68 each. "We need a smaller model."

## 2. Measured, a day

Middle run: 24 steps. Prices for a million tokens: input 4.00, from cache 0.40, writing 5.00, output 20.00.

| Part | Tokens a run | Price |
|---|---|---|
| Input, not from cache | 128,000 | 0.512 |
| From cache | 0 | 0 |
| Output and thinking | 8,500 | 0.170 |
| Together | | 0.682 |

From cache: **0**. Although it was switched on months ago.

## 3. Why?

Two requests compared:

```
< "Current time: 2026-05-04 10:15:07"
> "Current time: 2026-05-04 10:15:11"
```

First line of the instructions. Somebody had put it there for "orders of today".

Day is enough, and to the end. Afterwards: 85% from cache.

| | Tokens | Price |
|---|---|---|
| Not from cache: written | 19,200 | 0.096 |
| From cache | 108,800 | 0.044 |
| Output | 8,500 | 0.170 |
| Together | | 0.310 |

Less than half. One line moved.

## 4. Results of tools

`get_customer` gives back 6,100 tokens: all addresses, all contacts, history. Needed: 5 fields. Own short answer: 240 tokens, "ask for more with `details=true`". Was asked for more in 3% of runs.

`search_stock` is called once for each article: 9 calls. Now takes a list. Steps: 24 -> 13.

| | Price of a run |
|---|---|
| Written | 0.052 |
| From cache | 0.014 |
| Output | 0.104 |
| Together | 0.170 |

## 5. Quality

Cases (150): before 91%, after 93%. Two better, because the model was no longer confused by three addresses. That is luck or not, but not worse.

## 6. Smaller model?

Tried: 84%, limit is 90. No. Same model with less effort: 91%, output -35%: 0.170 -> 0.134. Taken.

## 7. Batch?

Somebody waits. No. Except for the nightly part (30% of runs): half the price there. 0.134 x (0.7 + 0.3 x 0.5) = 0.114.

## 8. Limits

40 steps, 1.00 for each run, 400 a day. Tried with an article that does not exist: it used to search for 200 steps. Ends at 40 with "Article 4711-X not found in any system. Here is the rest."

## 9. Count

| | A run | A month |
|---|---|---|
| Before | 0.682 | 9,302 |
| Time stamp | 0.310 | 4,228 |
| Tools | 0.170 | 2,319 |
| Effort | 0.134 | 1,828 |
| Batch at night | 0.114 | 1,555 |

-83%, same model, quality as before or better. And 3 times faster: 71 s -> 24 s.

Work: 4 days.

## What to notice

- The wish was "smaller model". It would have cost quality and saved less.
- Largest single step: one line at the wrong place.
- Fewer, smaller results made it cheaper, faster, and not worse.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
