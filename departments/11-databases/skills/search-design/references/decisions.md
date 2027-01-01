# Decisions for search

## Do you need a search engine at all?

| Situation | Choose |
|---|---|
| Under a million short texts, a simple search box, and the data is in PostgreSQL | The full-text search of PostgreSQL. No second system, no delay, no sync |
| Ranking matters, with typos, languages, facets, highlighting | A search engine |
| Logs and metrics for operations | A search engine, or a log service. Compare the price for each GB |
| "Find similar things", questions in free text | `vector-search`, usually together with word search |

The number of a million is a rule of thumb. The real question is if someone will own the second system.

## Elasticsearch or OpenSearch?

| | Elasticsearch | OpenSearch |
|---|---|---|
| License of the source | By default a choice of AGPLv3, SSPLv1 or Elastic License 2.0. Code in the `x-pack` folder: only Elastic License 2.0 | Apache License 2.0 |
| Behind it | Elastic | OpenSearch Software Foundation |
| Lifecycle of indexes | ILM | ISM |
| Testing relevance | `_rank_eval` | `_rank_eval`, and the Search Relevance Workbench |
| Word and vector search together | Retrievers with RRF. Check which subscription your feature needs | `hybrid` query, with a search pipeline, or from 3.10 with fusion inside the query |

Decide by: what your cloud runs as a service, the features you use today, the license rules of your company, and what the team knows. Speed is rarely the reason, and published comparisons are mostly made by one of the two sides. Test with your own queries.

They share old roots, but they are **two products** now. Clients, plugins and newer features do not fit across. Snapshots of a newer Elasticsearch are not a way to move. Plan a reindex from the source.

## Which field type?

| Value | Type | Reason |
|---|---|---|
| Title, description | `text` with the analyzer of the language, plus a `keyword` sub-field if you sort by it | Two questions, two fields |
| Product code such as `AB-1200` | `keyword` with a normalizer, plus a `text` field that keeps the parts | The standard analyzer cuts it at the hyphen |
| State, category, tenant | `keyword` | Exact filter and counting |
| Price, date | Number or `date` | Ranges |
| Customer number | `keyword` | It is looked up, and never added up |
| Free attributes, unknown keys | `flattened`, or `flat_object` in OpenSearch | One field. But no number ranges, and less exact search |
| A list of objects | Plain object. `nested` only if the pairs matter | A document with 100 nested objects is stored as 101 |

Without a mapping, a text becomes `text` with a `keyword` sub-field that **ignores values longer than 256 characters**. Long values are then missing in filters, without any error.

## How many shards?

```
expected size in 12 months / 30 GB, rounded up = primary shards
```

| Index | Primaries | Comment |
|---|---|---|
| 3 GB products | 1 | More would only cost |
| 90 GB documents | 3 | 30 GB each |
| Logs, 40 GB each day | 1, with rollover at 50 GB | The policy decides, not the calendar |
| 1,000 tenants with 10 MB each | 1 to 2 shared, with a filter on the tenant | 1,000 indexes would be 1,000 small shards |

Replicas: 1 is normal. They protect against the loss of a node, and they answer searches too. They do **not** protect against a wrong delete. That is what snapshots are for.

Above 1,000 shards for each data node (the default limit), new indexes are refused. Do not raise the limit. Reduce the shards.

## How does the data get in?

| Way | Choose it when | Risk |
|---|---|---|
| The app writes to both | Small system, and some loss is acceptable | The two drift apart as soon as one write fails |
| An outbox table, and a worker | Normal case for business data | A delay of seconds |
| Change data capture from the database | Many tables, or you cannot change the app | One more system to run |
| Full rebuild every night | Small data, and one day old is fine | Simple, and it repairs itself |

Whatever you choose, build the **full rebuild** first. You need it for each change of the mapping, and after every accident. And compare the counts of source and index every day.

Loading: bulk requests, doubled in size until it gets no faster. Several senders. On status 429, wait longer each time. For a first load: refresh off and no replicas, then set both back.

## Checked

Checked on 2026-12-31, with Elasticsearch 9.6 and OpenSearch 3.10 as the newest series: [shard size](https://www.elastic.co/docs/deploy-manage/production-guidance/optimize-performance/size-shards), [mapping limits](https://www.elastic.co/docs/reference/elasticsearch/index-settings/mapping-limit), [dynamic](https://www.elastic.co/docs/reference/elasticsearch/mapping-reference/dynamic), [keyword](https://www.elastic.co/docs/reference/elasticsearch/mapping-reference/keyword), [nested](https://www.elastic.co/docs/reference/elasticsearch/mapping-reference/nested), [aliases](https://www.elastic.co/docs/manage-data/data-store/aliases), [reindex](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reindex-indices), [indexing speed](https://www.elastic.co/docs/deploy-manage/production-guidance/optimize-performance/indexing-speed), [search speed](https://www.elastic.co/docs/deploy-manage/production-guidance/optimize-performance/search-speed), [rank evaluation](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval), [health](https://www.elastic.co/docs/troubleshoot/elasticsearch/red-yellow-cluster-status), [watermarks](https://www.elastic.co/docs/troubleshoot/elasticsearch/fix-watermark-errors), [circuit breakers](https://www.elastic.co/docs/troubleshoot/elasticsearch/circuit-breaker-errors), [snapshots](https://www.elastic.co/docs/deploy-manage/tools/snapshot-and-restore), [shard limit](https://www.elastic.co/docs/reference/elasticsearch/configuration-reference/miscellaneous-cluster-settings), [Elasticsearch license](https://github.com/elastic/elasticsearch/blob/main/LICENSE.txt), [OpenSearch](https://docs.opensearch.org/latest/about/), [OpenSearch versions](https://docs.opensearch.org/latest/version-history/), [OpenSearch reindexing](https://docs.opensearch.org/latest/im-plugin/reindex-data/), [OpenSearch hybrid search](https://docs.opensearch.org/latest/vector-search/ai-search/hybrid-search/index/), [OpenSearch ISM](https://docs.opensearch.org/latest/im-plugin/ism/index/), [judgments](https://docs.opensearch.org/latest/search-plugins/search-relevance/judgments/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
