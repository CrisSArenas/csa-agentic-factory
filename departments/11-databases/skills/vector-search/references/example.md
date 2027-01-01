# Example: "The search finds nothing for small customers"

*Made up. The arithmetic is real.*

## 1. The situation

A help desk searches in the documents of 900 customers. 3.2 million pieces, 1,024 dimensions, pgvector 0.7, HNSW with the default settings. Average quality: "good". But three small customers complain.

## 2. What the team wanted to do

Buy a dedicated vector store. Two weeks of work, and a second copy of all data. First, we measure.

## 3. The test

120 questions from the log, with their customer. The truth comes from exact search on a replica.

```
$ python scripts/recall.py --truth exact.csv --found index.csv --k 10 --min 0.95 --groups groups.csv
recall@10   0.861   120 questions
  large     0.962    60 questions
  medium    0.934    40 questions
  small     0.412    20 questions
```

Check: (60 x 0.962 + 40 x 0.934 + 20 x 0.412) / 120 = (57.72 + 37.36 + 8.24) / 120 = **0.861**.

The mean hides it. For small customers, more than half of the right pieces are missing.

## 4. Is it the model or the index?

The same 20 questions with **exact** search against rated documents: 0.91. So the model is fine. It is the index.

## 5. Why

The index gives 40 candidates (`hnsw.ef_search` = 40). After that, the filter for the customer works.

| Customer | Share of all pieces | Candidates left of 40 |
|---|---|---|
| Large | 30% | 12 |
| Medium | 6% | 2.4 |
| Small | 0.02%, or 640 pieces | 0.008 |

By chance, a small customer would get nothing at all. It was 0.412 only because similar texts often belong to the same customer.

## 6. Four ideas, all measured

| Idea | Small | Large | Time, slowest 5% |
|---|---|---|---|
| Now | 0.412 | 0.962 | 9 ms |
| `ef_search` = 400 | 0.655 | 0.991 | 41 ms |
| Upgrade to 0.8 or later, scanning on | 0.958 | 0.985 | 74 ms |
| **Small customers without the vector index** | **1.000** | 0.962 | 11 ms |

The last one is the simplest. With 640 pieces, an exact search is a matter of a few milliseconds. We need only a normal index on `customer_id`, and the planner takes it when the filter is narrow.

Where is the border? We measured exact search for different sizes:

| Pieces of this customer | Exact search |
|---|---|
| 640 | 3 ms |
| 10,000 | 14 ms |
| 50,000 | 66 ms |
| 200,000 | 260 ms |

We chose: up to 20,000 pieces exact, above that with the vector index and scanning on. Of 900 customers, 861 are below the border.

## 7. The result

| | Before | After |
|---|---|---|
| recall@10, all | 0.861 | 0.986 |
| recall@10, small | 0.412 | 1.000 |
| Slowest 5% | 9 ms | 38 ms |
| New systems | | none |

38 ms is slower than 9 ms. The goal was 100 ms, so it is a good trade. We say it openly in the report.

## 8. What stays

- The 120 questions, without personal data, are in git. The test runs each week, by group.
- An alert when a group falls below 0.95.
- The border of 20,000 is written down with the measurement, and not as a magic number in the code.

## What to notice

- The complaint of three customers was worth more than the good average.
- Question 1 (index) came before question 2 (model). Otherwise, the team would have bought a new model or a new store, and kept the mistake.
- The best repair was to use **less** vector index.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
