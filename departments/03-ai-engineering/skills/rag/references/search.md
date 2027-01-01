# Search

## What finds what?

| | Good for | Bad for |
|---|---|---|
| Keywords (BM25) | Names, numbers, error codes, special terms | "Car" and "vehicle" |
| Meaning (vectors) | Other words for the same, questions in other languages | `ERR-4417`, names, "not" |
| Both | Almost always the best | A bit more work |

Join by place, and not by points (the points cannot be compared):

```python
def join(lists, k=60):
    score = {}
    for hits in lists:
        for place, doc in enumerate(hits, 1):
            score[doc] = score.get(doc, 0) + 1 / (k + place)
    return sorted(score, key=score.get, reverse=True)
```

## Re-ranking

Take 50 from both, a second model reads question and piece **together**, and sorts. Keep the best 3 to 8. Often the largest jump after cleaning. Costs 50 to 300 ms.

## The question

| Sign | Do |
|---|---|
| "And for part-time?" in the third round | Make a complete question out of the conversation, before searching |
| Two questions in one | Split, search twice |
| Words of the askers are different from those of the documents | List: "sick note" = "certificate of incapacity". Or meaning search |
| "Newest", "since May" | Filter by date, out of the question, by code |

## Filters

Rights, language, country, valid today: **before** or within the search. If you filter the best 20 afterwards, sometimes nothing is left, and "not found" is wrong. Check how your store does it with approximate search.

## Measuring

```
recall@5 = questions whose right piece is among the first 5  /  all questions with an answer
```

Also @20 and @50: if it is not among 50, re-ranking cannot help.

| Step | @5 | @50 | ms |
|---|---|---|---|
| Keywords | 54% | 78% | 12 |
| + titles in front | 66% | 84% | 12 |
| + meaning, joined | 74% | 96% | 45 |
| + re-ranking | 90% | 96% | 190 |

Such a table for **your** questions. With it, each decision is simple.

## How many pieces?

As few as are enough. More pieces: more similar wrong ones, more price, slower. Try 3, 5, 10.

## Without hits

Limit for the points? They are hard to compare between questions. Better: the model decides whether the pieces answer the question, and may say no. Plus the points of re-ranking as a second sign.

## Let the model search itself

For difficult questions: search as a tool, several times, with own words. Finds more, costs more, takes longer. Give it at most N searches. First try whether simple search is enough.

## Which embedding model?

Test two or three with your 50 questions, in your language. Not by a ranking. Store: `vector-search`. Below some 100,000 pieces nearly everything is fast enough, also PostgreSQL.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
