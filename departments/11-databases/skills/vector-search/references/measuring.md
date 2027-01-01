# Measuring recall

## What the number means

Recall@10 = how many of the 10 right ones are among the 10 found, divided by 10. At 0.95, one result in twenty is missing. Nobody gets an error for it.

"Right" can mean two things, and they need two files:

| Measure | The truth is | Command |
|---|---|---|
| Recall of the **index** | The same question with exact search | `recall.py --truth exact.csv --found index.csv --k 10` |
| Recall of the **retrieval** | Documents that people marked as good | `recall.py --truth rated.jsonl --found index.csv --k 10 --rated` |

Measure the exact search against the rated file too. That is the best any index can reach with this model. If exact search reaches 0.70, better index settings will never bring 0.80.

## The questions

- At least 100, from the real log. With 100 questions, a change of one or two points is noise.
- With the filters, tenants and rights of production.
- Groups: large and small tenants, languages, short and long questions. Write them in `groups.csv`.
- Some questions **without** an answer in the data. They show if you need a distance limit.

Remove personal data before the file goes into git.

## Making the files with pgvector

Use a copy or a replica, because an exact search reads everything. First the truth:

```sql
begin;
set local enable_indexscan = off;
select q.query, n.id
from test_questions q
cross join lateral (
  select c.id, c.embedding <=> q.embedding as distance
  from chunks c
  where c.tenant_id = q.tenant_id
  order by c.embedding <=> q.embedding
  limit 10
) n
order by q.query, n.distance;
commit;
```

Then the same query without the line `enable_indexscan`, with the settings of production. Save each result as a `.csv` with the header `query,id`.

**Check with `explain` that the first run does not use the vector index, and that the second one does.** If both use the same plan, recall is 1.0 and means nothing. This is the most common mistake here. A small table, a cheap filter, or the wrong operator class are the usual reasons.

In Elasticsearch, the exact way is a `script_score` query or the `dense_vector` query. In other stores, look for "exact" in the documentation.

## Reading the output

```
recall@10: 0.296  over 200 queries
perfect: 24, zero: 112, too few results: 140
  large: 0.940  over 60 queries
  small: 0.020  over 140 queries
lowest: q089 (0.00), q090 (0.00), q091 (0.00), q092 (0.00), q093 (0.00)
BELOW 0.95: all queries, group large, group small
```

| You see | It means |
|---|---|
| `too few results` is high | The filter removes the candidates. Not a question of the model |
| Many at 0, the rest perfect | A group has a problem, and not the setting |
| All a little under 1 | Normal. More candidates will help |
| Good against exact, bad against rated | The index is fine. Look at the model, the pieces of text, and word search |

A question without any result counts as 0. The script never leaves it out, because leaving it out is how bad numbers become good ones.

Exit codes for the build: 0 fine, 1 below `--min`, 2 could not run, 3 some questions had no truth.

## A table for each setting

| `ef_search` | Recall@10 | Middle time | Slowest 5% |
|---|---|---|---|
| 40 | fill in | fill in | fill in |
| 100 | | | |
| 200 | | | |

Use the same questions, a warm cache, and the normal load next to it. Choose the **smallest** value that reaches the target. After that the curve is flat: you pay time, and get almost nothing.

## Equal distances

If several documents have the same distance, exact search and index may choose different ones. Recall then looks worse than it is. Remove doubled texts first. They also push other good results out of the list.

## When to measure again

After each change of the index, the version, the model or the filter. When the data has grown by half. And once a week by itself, with the same questions, and an alert below the target.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
