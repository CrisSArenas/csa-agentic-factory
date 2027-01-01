# Decisions for vector search

## Where do the vectors live?

| Situation | Choose | Price |
|---|---|---|
| The data is in PostgreSQL, up to some millions of vectors | **pgvector** in the same database | It shares memory with the rest. A large index build can disturb the application |
| You already run Elasticsearch or OpenSearch, and need words and meaning together | Their vector fields | Changes become visible a little later. More memory on each data node |
| You already run MongoDB | Its vector search | Check if it exists for your kind of installation and version |
| Tens of millions and more, or many searches with filters, or vectors are the product | A **dedicated** store, such as Qdrant, Milvus, Weaviate or Pinecone | A second copy of your data: sync, rights, backup, deletes and one more bill |
| Under 50,000 vectors that rarely change | A file and an exact search in the application | Nothing to run |

The numbers are rules of thumb. Before you take a second system, answer in writing: who keeps both in step, and how do you prove that a deleted document is gone from both?

Good reasons to move: a measured limit of memory, build time or speed. Bad reasons: a comparison on the web, or "we do AI now".

## Which index?

| | No index (exact) | HNSW | IVFFlat |
|---|---|---|---|
| Recall | 1.0 | High, and can be set | Lower for the same speed |
| Build | None | Slow, much memory | Faster, less memory |
| Empty table | Fine | Fine | Bad: the groups are learned from the data that is there |
| Use it when | The filter leaves few rows, or the data is small | Normal case | Memory or build time is short |

Settings in pgvector, with the defaults:

| Setting | Default | Effect |
|---|---|---|
| `m` | 16 | More links for each vector: better recall, larger index. Needs a rebuild |
| `ef_construction` | 64 | More care while building. Needs a rebuild |
| `hnsw.ef_search` | 40 | More candidates for each search. Can be set for each query |
| `hnsw.max_scan_tuples` | 20,000 | How far it scans on when the filter removes too much |
| `lists` | none | Rows / 1,000 up to one million rows, above that the square root of the rows |
| `ivfflat.probes` | The square root of `lists`, since 1.0. Before: 1 | Groups that are searched |

**Version 1.0 changed two defaults** (December 2026). HNSW now scans on when a filter removes results, and IVFFlat searches more groups. So after an upgrade, results get better and some queries get slower. Queries with a limit on the *distance* need a different form. Read the upgrade notes first. Version 1.0 needs PostgreSQL 15 or newer.

## How much memory?

```
pgvector:  vector  = 4 x dimensions + 8 bytes      halfvec = 2 x dimensions + 8 bytes
```

| 5 million vectors with 1,536 dimensions | Bytes each | Together |
|---|---|---|
| `vector` | 6,152 | 30.8 GB |
| `halfvec` | 3,080 | 15.4 GB |
| Binary, as `bit` (dimensions / 8 + 8) | 200 | 1.0 GB |

The links of the index come on top. HNSW is fast only when the index fits in memory. When it does not, the time jumps from milliseconds to seconds.

Ways to make it smaller, from harmless to risky:

1. Do not store what nobody searches: old versions, empty or doubled pieces.
2. `halfvec`. The loss is mostly tiny, but measure it.
3. Fewer dimensions, only if the model was trained for that.
4. Binary vectors to find 100 to 200 candidates, and then sort them again with the full ones.

Indexes in pgvector accept up to 2,000 dimensions for `vector`, and up to 4,000 for `halfvec`. Elasticsearch makes vectors smaller by default: `bbq_hnsw` from 384 dimensions, and `int8_hnsw` below.

## Filters and tenants

| The filter leaves | Choose |
|---|---|
| Few rows, up to some ten thousand | A normal index on the filter column, and exact search |
| A large part of the rows | The vector index, with scanning on, or more candidates |
| One of a few fixed values | A partial vector index for each value |
| One tenant out of many | Partitions by tenant. Large ones get their own vector index, and small ones are searched exactly |

Tenants in one shared index disturb each other: the vectors of one customer change recall and speed for the others. In dedicated stores, look for the same idea under the names namespace, tenant or payload index. In Qdrant, make the index for the filter field **before** you load the data. In OpenSearch, some forms filter after the search and return fewer than `k`.

## Words and meaning together

Join the two lists by **rank**, and not by score. The scores have different scales. Reciprocal rank fusion gives each document `1 / (60 + rank)` from each list, and adds them up.

| Document | Rank by words | Rank by meaning | Sum |
|---|---|---|---|
| A | 1 | 10 | 1/61 + 1/70 = 0.0307 |
| B | 3 | 3 | 2/63 = 0.0317 |

B wins, because both agree on it. 60 is the usual constant.

## Is a reranker worth it?

It reads question and document together, so it is more exact, and much slower. Use it on 20 to 100 candidates. It is worth it when the good document is **in** the first 50, but not in the first 5. If it is not in the first 50, a reranker cannot help.

## Checked

Checked on 2026-12-31: [pgvector 1.0](https://github.com/pgvector/pgvector), [its changes](https://github.com/pgvector/pgvector/blob/master/CHANGELOG.md), [pgvector 0.8.7](https://github.com/pgvector/pgvector/tree/v0.8.7), [Elasticsearch vector field](https://www.elastic.co/docs/reference/elasticsearch/mapping-reference/dense-vector), [Elasticsearch tuning](https://www.elastic.co/docs/deploy-manage/production-guidance/optimize-performance/approximate-knn-search), [Elasticsearch fusion](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion), [reranking](https://www.elastic.co/docs/solutions/search/ranking/semantic-reranking), [OpenSearch engines](https://docs.opensearch.org/latest/mappings/supported-field-types/knn-methods-engines/), [OpenSearch filters](https://docs.opensearch.org/latest/vector-search/filter-search-knn/index/), [OpenSearch hybrid](https://docs.opensearch.org/latest/vector-search/ai-search/hybrid-search/index/), [MongoDB vector search](https://www.mongodb.com/docs/vector-search/), [Qdrant indexes](https://qdrant.tech/documentation/manage-data/indexing/), [Pinecone freshness](https://docs.pinecone.io/guides/index-data/check-data-freshness), [Pinecone tenants](https://docs.pinecone.io/guides/index-data/implement-multitenancy). Milvus and Weaviate are named as options only. Their details were not checked.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
