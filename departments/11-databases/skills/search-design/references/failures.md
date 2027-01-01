# Search failures: sign, cause, proof, repair

All commands here only read, unless it says **changes**. They work in Elasticsearch and OpenSearch.

## A. Cluster health

```
GET _cluster/health
GET _cat/shards?v&h=index,shard,prirep,state,node,unassigned.reason&s=state
GET _cluster/allocation/explain
```

**Yellow** means that copies are missing. All data is there. **Red** means that at least one primary is missing: searches return only a part, or an error.

| `allocation/explain` says | Cause | Repair |
|---|---|---|
| Same shard is already on this node | One node, and replicas wanted | Normal for a test system: replicas to 0. In production, add a node |
| Disk above the low watermark | A node is over 85% full | Delete old **indexes**, or add disk. Single deleted documents free nothing at first |
| A filter or awareness rule forbids it | A node with this label or zone is gone | Bring it back, or change the rule |
| Too many failed tries | An error that repeats, for example a missing synonym file | Read the error in the answer, repair it, then `POST _cluster/reroute?retry_failed=true` (**changes**) |
| No valid copy of the shard | The nodes that had it are gone | First bring the node back. Then a snapshot. See below |

**The trap in red:** guides on the web propose `allocate_empty_primary` with `accept_data_loss`. It makes the cluster green, and deletes the shard for good. If the lost node comes back later, its copy is deleted too. Green is not the goal. The data is.

## B. Writes are refused

| Message | Cause | Repair |
|---|---|---|
| `index has read-only-allow-delete block` | A node passed 95% disk, and its indexes were locked | Free space first. The lock goes away by itself when the node is below the high watermark (90%) |
| `429`, `TOO_MANY_REQUESTS`, rejected execution | More work than the queues can hold | Fewer parallel senders, and waiting longer after each refusal. A larger queue only hides it |
| `circuit_breaking_exception`, `Data too large` | Memory of the heap is nearly full. The main limit is 95% | Find the large query or aggregation. Fewer shards, smaller bulks. Act when it stays above 85% |
| `Limit of total fields [1000] has been exceeded` | Somebody sends keys as field names, for example an id | Look for fields such as `user_8812`. Use `flattened` or a list of pairs. Do **not** raise the limit |
| `mapper_parsing_exception` | The value does not fit the type: a text in a date field | The first document of a new index decided the type. Write the mapping by hand |
| An alias refuses writes | It points to several indexes, and none is marked | Set `is_write_index` for one |
| More than the allowed shards | The limit for each node, 1,000 by default | Fewer shards, longer periods for each index |

## C. Hits are missing

| Sign | Cause | Proof |
|---|---|---|
| The document is there by id, but not in the search | Terms do not meet, or a filter removes it | `_explain` with its id |
| It is missing since the load | It failed inside a bulk request that returned 200 | `errors: true` in the answer, and the single items |
| Long values cannot be filtered | `ignore_above` is 256 in the automatic mapping | `_mapping`, and the length of the value |
| A list of objects matches wrong pairs: "red" and "XL", but no article is both | Plain objects lose the pairs | Search for a pair that does not exist |
| Counts in a facet are a little wrong | Each shard sends only its own top values | `sum_other_doc_count` and `doc_count_error_upper_bound` in the answer |
| Exactly 10,000 hits | The count stops there by default | `track_total_hits`. Only if someone needs the exact number |
| Nothing after page 1,000 with 10 hits each | `max_result_window` is 10,000 | `search_after`, with a point in time |

## D. Slow

| Sign | Look at | Repair |
|---|---|---|
| All searches are slow | Many small shards: `_cat/shards` | Combine them, rebuild with fewer |
| One kind of search is slow | `"profile": true` in the query | Often a wildcard at the start of a word, a script, or `nested` |
| Slow only after a restart | The files are not in the memory of the system yet | Leave half of the memory to the system |
| Slow during loading | Refresh and merges | A longer `refresh_interval`, smaller load |
| Filters on numbers that are ids | The number type is made for ranges | `keyword` |

## E. Rebuild and switch

| Sign | Cause | Repair |
|---|---|---|
| Deleted documents are back | They were deleted while the copy ran | Keep a list of deletes, and repeat them before the switch |
| New changes were overwritten by old data | The copy came later than the change | Copy with `op_type: create`, so that it only adds what is missing |
| The new index has strange types | It was not created before the copy, so the types were guessed | Mapping and settings are **not** copied. Create the index first |
| A short moment without hits | The alias was removed in one call and added in another | Both actions in one call, with `must_exist` on the `remove` |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
