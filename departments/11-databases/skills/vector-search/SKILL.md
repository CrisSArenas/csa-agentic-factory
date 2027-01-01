---
name: vector-search
description: "Designs, measures and repairs search by meaning with embeddings: pgvector or a dedicated store, HNSW and IVFFlat, filters and tenants, hybrid search, reranking, recall@k, model changes and memory cost. Use when someone stores embeddings, builds semantic search or retrieval for RAG, asks which vector database to take, gets too few or wrong neighbors, loses results after adding an index or a WHERE filter, or needs to measure recall or lower the memory of vectors."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Vector search

A vector index gives **approximate** answers, and it never tells you when they are wrong. There is no error, only worse results. So the one thing you must have is a measured recall. Everything else can be changed later.

## When to use

- Embeddings must be stored and searched, for RAG, similar items or duplicates
- Results became fewer or worse after an index, a filter or an update
- A choice between pgvector and a dedicated vector store
- Not for cutting texts into pieces, prompts and answers. Use `rag`
- Not for search by words only. Use `search-design`

## Three questions that people mix up

| Question | Compare | If it is bad, change |
|---|---|---|
| 1. Does the **index** find what an exact search finds? | Index against exact search | Index settings, filters, memory |
| 2. Does the **model** put good documents near the question? | Exact search against rated documents | Model, text pieces, hybrid search |
| 3. Is the **answer** good? | The answer against the expected one | Prompt and context. Use `evals` |

Always in this order. Many teams buy a better model, although question 1 was the problem.

## Steps

### 1. Write down the numbers

How many vectors now and in a year, dimensions, searches per second, how fast, how fresh, which filters, and how many rows the **narrowest** filter leaves. The last one decides more than all the others.

### 2. Try without an index

Exact search is always right, and has no settings. With a filter that leaves some ten thousand rows, it is often fast enough. Measure it. If it is, you are done.

### 3. Choose the store

Start with the database you already have. Permissions, backup and transactions are then solved. Move to a dedicated store only for a measured reason. See [decisions](references/decisions.md).

### 4. Keep the recipe next to the vector

Store for each row: the id of the source, the model with its version, the dimensions, a hash of the text, and the time. Vectors of two models can **never** be compared, even if the length is the same. Use the distance that the model was trained for, and the index class that belongs to it.

### 5. Load first, then build the index

Loading into a finished index is slower. HNSW is the normal choice. IVFFlat is smaller and faster to build, but needs data before it is made.

### 6. Plan the filter together with the index

In pgvector, the filter works **after** the index has chosen its candidates. With 40 candidates and a filter that fits 10% of the rows, about 4 remain. Since version 1.0, HNSW scans on by itself until it has enough. In older versions, you must turn that on.

### 7. Measure recall

Take at least 100 real questions, and the same filters as in production. Run each one exactly and with the index. Then:

```
python scripts/recall.py --truth exact.csv --found index.csv --k 10 --min 0.95 --groups groups.csv
```

`--groups` shows large and small tenants apart. A good mean can hide that small customers find nothing. How to make the files is in [measuring](references/measuring.md).

### 8. Turn one knob at a time

More candidates while searching (`hnsw.ef_search`) first. It needs no rebuild. Then the build settings. Write down recall **and** time for each step, and stop when the target is reached. 0.95 is a common target and only a rule of thumb.

### 9. Add words, then a reranker

Embeddings are weak with codes, names and numbers. Run a word search beside it, and join the two lists by rank. Then let a reranker sort the first 50, if the time allows it. Keep each part only if the rated questions show a gain.

### 10. Plan the life of the data

- **Delete:** if a source is deleted, its vectors must go too. Much of a text can be guessed from its vector, so protect vectors like the text.
- **New model:** a second column or collection, fill it, measure, switch, keep the old one for some weeks.
- **Every week:** run step 7 again. Recall can sink when the data grows.

## Done when

- Recall against exact search is measured with real filters, for each important group
- Rated questions show that the right documents come, and the file is in git
- Rights and tenants are filtered on the server, and a test proves that a foreign document is never found
- The memory was calculated, and the vectors can be built again from the source

## Common mistakes

- Trusting an index because "the results look good". Nobody sees what is missing.
- Testing without the filter that production uses.
- Using the cosine operator with an index that was built for L2. The index is then not used at all.
- Showing the 10 nearest, even when nothing fits. The nearest is not always near. Set a limit, and test it with questions that have no answer.
- Changing model and index on the same day. Afterwards nobody knows what helped.
- Comparing stores by published speed, without asking at which recall it was measured.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Store, index, size, filters, hybrid, reranker. Also the checked pages |
| [references/measuring.md](references/measuring.md) | You make the test files and read the numbers |
| [references/failures.md](references/failures.md) | You have too few, wrong or slow results |
| [references/example.md](references/example.md) | You want to see a complete case |
| `scripts/recall.py` | You have two files with ids. It only reads files |

Not connected to or approved by pgvector, PostgreSQL, Elastic, OpenSearch, Qdrant or Pinecone.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
