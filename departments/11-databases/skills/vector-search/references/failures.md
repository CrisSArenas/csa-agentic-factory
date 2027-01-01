# Vector search failures: sign, cause, proof, repair

There is almost never an error message. So measure first which of the three questions from `SKILL.md` is bad.

## A. Too few results

| Sign | Cause | Prove | Repair |
|---|---|---|---|
| 10 wanted, 3 come, only with a filter | The filter works after the index chose its candidates | The same query without the index gives 10 | pgvector 1.0: it scans on by itself. Older: `hnsw.iterative_scan`. Or a partial index, or partitions for the large filters |
| Small customers find nothing | Their vectors are rare among all others | `recall.py --groups` shows them apart | For a very narrow filter, search without the vector index. An index on `tenant_id` is enough there |
| Fewer after a change of the limit | `hnsw.ef_search` is smaller than `LIMIT` | 40 is the default. `LIMIT 100` cannot be filled | At least as large as the limit, better twice |
| New documents are missing | They are not embedded yet, or the store shows them later | Compare the number of sources with the number of vectors | An alert for the age of the oldest source without a vector |

## B. Wrong results

| Sign | Cause | Prove | Repair |
|---|---|---|---|
| Nonsense since a certain day | Two models in one column | Group by the model name stored with each row | Embed everything with one model. Never mix |
| Nonsense from the start | Question and documents are embedded differently | Embed a document as if it were a question. Does it find itself? | Many models need a different prefix or mode for questions. Read the page of the model |
| Similar, but not the answer | The pieces are too large, or contain several topics | Read ten results by hand | Cut by meaning. See `rag` |
| Product codes and names fail | Embeddings do not know letters well | Search for an exact code | Add a word search, and join by rank |
| The same text five times | Old versions, or copies | Group by the hash of the text | Remove doubles before embedding |
| There is always an answer, even for nonsense | The nearest is always returned | Ask questions without an answer | A limit for the distance, **measured** with good and bad pairs. A limit belongs to one model |

## C. Slow

| Sign | Cause | Prove | Repair |
|---|---|---|---|
| Seconds and not milliseconds | The index is not used | `EXPLAIN` shows a Seq Scan | The operator must fit the index: `<=>` with `vector_cosine_ops`. And `ORDER BY` the distance directly, ascending, with a `LIMIT` |
| Suddenly slow after growth | The index does not fit in memory anymore | Size of the index against the memory. Many blocks read from disk | `halfvec`, fewer old rows, more memory |
| Slow only for the first searches | Cold after a restart | The second run is fast | Load the index into memory after the start (`pg_prewarm`) |
| Slow with a filter since the upgrade to 1.0 | It now scans on until enough are found | Compare with `hnsw.iterative_scan` off, **and** compare the recall | It was fast before because it found too little. Help with a partial index |
| The model needs longer than the database | Embedding the question, or the reranker | Measure each step | Keep the vectors of common questions. Rerank fewer |

## D. Building and changing

| Sign | Cause | Repair |
|---|---|---|
| The build takes days | The graph does not fit into `maintenance_work_mem` | Raise it for this session, after you calculated it. Use more parallel workers. Load first, and build afterwards |
| The index is refused: too many dimensions | The limit is 2,000 for `vector` and 4,000 for `halfvec` | `halfvec`, or a model with fewer dimensions |
| IVFFlat became bad over months | The groups were learned from old data | Rebuild with `REINDEX INDEX CONCURRENTLY` |
| Recall sinks after many deletes | Dead entries in the graph | Vacuum, and a rebuild when the measurement says so |
| Replication falls behind during the build | A large index writes much log | Build in a quiet hour |

## E. Rights and privacy

| Sign | Cause | Repair |
|---|---|---|
| A user sees a foreign text | The filter was missing in one query | The filter belongs to the server, in one place. In PostgreSQL, row-level security can enforce it. Write a test with two tenants |
| A deleted document still appears | Its vectors, or the cached answer, are still there | Delete by the id of the source, everywhere. Check the count afterwards |
| Somebody wants to export "only the vectors" | They seem harmless | Much of the text can be guessed from them. Treat them like the text |

## F. "The new model is better"

- **Sign:** a demo with five questions.
- **Prove:** the rated questions, with **exact** search for both models. Otherwise you compare index settings.
- **Then:** a second column, fill it, measure, switch for a small part of the users, and keep the old one for some weeks.
- Changing the model means embedding everything again. Calculate the price and the time first: number of pieces x tokens each x price.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
