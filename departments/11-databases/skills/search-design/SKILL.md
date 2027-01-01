---
name: search-design
description: "Designs and repairs search with Elasticsearch and OpenSearch: mappings, analyzers, synonyms, relevance tests, shards, bulk loading, aliases, reindexing without a stop, and cluster health. Use when a search box shows wrong, missing or badly ordered hits, a product code or plural is not found, a mapping must change, an index must be rebuilt, the cluster is yellow or red, or there are errors such as Limit of total fields, circuit_breaking_exception, 429 or read-only-allow-delete."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Search design

A search engine finds **terms**, not meaning and not text. What the analyzer stored is all that can be found. So most "bad search" is decided when the document is written, and not when the user searches.

## When to use

- A new search for a shop, an archive, documents or logs
- Users do not find what exists, or the best hit is on page two
- A field type or analyzer must change
- The cluster is yellow, red, slow, or refuses writes
- Not for search by meaning with embeddings. Use `vector-search`. For both together, start here with the word part
- Not when a search inside the existing SQL database is enough. Say so: a second system is a second thing to keep in step

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `_search`, `_analyze`, `_explain`, `_rank_eval`, `_cat/...`, `_cluster/health`, `_cluster/allocation/explain` | Anything with `PUT`, `POST` or `DELETE` that changes an index, alias, template or cluster setting |
| Reading `_mapping` and `_settings` | `_reindex`, `_delete_by_query`, `_forcemerge`, `_cluster/reroute`, closing an index |

The index must never be the only place where the data lives. If nobody can rebuild it from a source, write that as the first risk.

## Steps

### 1. Collect real searches

Take 50 to 100 from the log: the most frequent ones, the ones with zero hits, and ten that the business cares about. For each, write two or three documents that **should** be on top. This list is the most valuable part of the work. Without it, each change is only an opinion.

### 2. Measure before you change

Use the ranking evaluation API on the list. Choose one number that fits the use: "a good hit in the first 3" for a shop, recall for a legal archive. See [relevance](references/relevance.md).

### 3. Look at the terms

For each search that fails, ask what was stored and what was asked:

```
GET products/_analyze
{ "field": "name", "text": "AB-1200 Running Shoes" }
```

If the terms of the document and of the search do not meet, no boost will help.

### 4. Write the mapping by hand

- `"dynamic": "strict"` for data that you own. Otherwise one wrong document creates fields that stay forever.
- Text for people: `text`. Codes, states, names for filters and sorting: `keyword`. Often both, with a sub-field.
- Numbers that are only looked up, such as a customer number: `keyword`.
- Unknown keys from outside: one `flattened` field (in OpenSearch `flat_object`), and not a thousand fields.
- `nested` only if two values must match in the **same** object of a list. It costs one hidden document for each object.

### 5. Build the query in layers

1. **Filter** for yes or no: tenant, state, rights. No score, and it can be cached.
2. **Must**: the words, with a clear rule for how many have to match.
3. **Should**: what makes one hit better, such as an exact phrase, popularity or date.

Rights belong in the filter, built on the server. Never let the browser send a query body.

### 6. Size the shards

Aim for 10 to 50 GB for each shard, and fewer than 200 million documents. An index of 3 GB needs **one** primary shard. The number of primaries is fixed when the index is made. For logs, let the lifecycle policy start a new index by size.

### 7. Always read and write through an alias

The application knows only `products`. Behind it is `products_v7`. So every later change of the mapping is a switch, and not a stop.

### 8. Rebuild without a stop

New index, copy, catch up, compare, switch the alias in one call, keep the old one. The hard part is what changes **during** the copy, above all deletes. The [example](references/example.md) shows it.

### 9. Prove it

Run step 2 again with the new index. Look at the searches that became **worse**, not only at the average.

## Done when

- The list of searches with good answers is in git, and has a number from before and after
- Each field in the mapping is there for a query that someone can name
- The application uses an alias, and the way back is one call
- Health is green, or each missing copy is explained
- A snapshot was restored as a test

## Common mistakes

- Repairing one search with a boost, and breaking twenty others that nobody checked.
- Five primary shards "for later". Many small shards are slower and use more memory than one good one.
- `refresh=true` after every write, because a test did not find its document. Use `wait_for` in the few places that need it.
- Reading only the status 200 of a bulk request. Single documents can fail inside it: check `errors`.
- Synonyms while indexing. Each new word then needs a full rebuild. Put them into the search analyzer.
- Paging with `from` up to page 1,000. Use `search_after`.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Elasticsearch or OpenSearch, field types, shards, how to load. Also licenses and checked pages |
| [references/relevance.md](references/relevance.md) | You improve the order of the hits |
| [references/failures.md](references/failures.md) | You have an error, a yellow or red cluster, or missing hits |
| [references/example.md](references/example.md) | You want to see a complete case with a rebuild |

Not connected to or approved by Elastic or the OpenSearch project.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
