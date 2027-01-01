# Example: an own model for 300 lawyers

*Made up. Prices are made up. The arithmetic is real.*

## 1. The wish

A law firm: "The files may not leave our house. We want the largest open model. Offer: a server with 8 cards, 310,000."

## 2. The need, asked

| | |
|---|---|
| People | 300. In the busiest minute write at the same time: 12, measured with a chat tool |
| Input | A file: usually 6,000 tokens, at most 60,000 |
| Answer | 500 |
| Until the first word | 3 seconds are fine |
| Busy | 9:00 to 18:00, five days |

12 at the same time, and not 300. This number changes everything.

## 3. Which model?

40 tasks from their work, without real names, judged blind by three lawyers:

| Model, open | Size | Good enough |
|---|---|---|
| Largest in the offer | 400 billion | 34 of 40 |
| Middle | 70 billion | 33 |
| Small | 24 billion | 31 |
| Very small | 8 billion | 22 |

Between 34, 33 and 31, with 40 tasks, there is hardly a proven difference. Clearly worse is only the smallest. So: 24 billion, and if it does not do, 70.

## 4. Does it fit?

24 billion in 8 bit: 24 GB. From its `config.json`: 40 layers, 8 KV heads, 128 for each head.

```
2 x 40 x 8 x 128 x 2 bytes = 163,840 bytes for a token = 0.16 MB
```

| Case | Tokens | Memory |
|---|---|---|
| 12 usual | 12 x 6,500 = 78,000 | 12.8 GB |
| 12 usual, and 2 large | 78,000 + 121,000 = 199,000 | 32.6 GB |

24 + 32.6 + 2 = 58.6 GB. One card with 80 GB, at 90% = 72. **It fits on one.**

Instead of eight.

## 5. Trial, two days, rented with an end time

| Users at the same time | First word, p95 | Tokens a second, each | Total |
|---|---|---|---|
| 1 | 0.9 s | 48 | 48 |
| 12 | 1.7 s | 35 | 420 |
| 24 | 3.1 s | 24 | 580 |
| 40 | 7.8 s | 13 | 520, the bend |

12 are easy, 24 just possible. Calculated at most for one user: 2,000 GB/s / 24 GB = 83. Measured 48. About 60% of the theory, that is usual.

What was surprising: 60,000 tokens need 11 seconds until the first word. But 70% of questions are a second question to **the same** file. With remembering equal beginnings (prefix cache): 0.6 s.

## 6. What does it cost?

| | For three years |
|---|---|
| Offer, 8 cards | 310,000 + power + people |
| **Two machines with one card each**, in their house | 62,000 + power 9,000 + a fifth of a person |
| Open model at a provider in the country, by token | 300 people x 12 questions x 220 days x 6,500 tokens = 5.1 billion a year x 0.40 = 2,060 a year |

The third number made the room quiet. 6,200 in three years.

"But the files may not leave the house." Who says that? The rule of the firm of 2016. The law and the chamber of lawyers allow suppliers under conditions. They asked their chamber, in writing. Answer after three weeks: for most files yes, with a contract. For some mandates not.

## 7. Decision

One machine with one card in the house, for the sensitive ones and for learning. For the rest the provider. The same model at both, the same form of the API. If the card dies, the sensitive ones wait, and everybody knows it.

After half a year: 84% of questions go to the provider. The own card is busy for 4% of the time. And it gives peace for 16%. This price was known and wanted.

## What to notice

- 12 at the same time, and not 300 people.
- The largest model was hardly better than one with a seventeenth of its size.
- The sentence "may not leave the house" was ten years old.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
