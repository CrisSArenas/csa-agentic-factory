# Example: "The search is bad, we need AI"

*The shop and all numbers are made up.*

## 1. The request

> Customers say that the search is bad. Please change to vector search.

3.2 million products, 2.2 KB each, so about 7 GB. The index has 5 primary shards with one copy, together 10 shards. The mapping was created automatically.

## 2. A number first

From the log we take 60 searches: 30 frequent ones, 20 with zero hits, and 10 from the sales team. Two people from sales rate the hits. The number we use: a good hit in the first 3.

**Today: 46 of 60, or 76.7%.**

The 14 that fail:

| Kind | Number | Example |
|---|---|---|
| Product codes | 9 | `AB-1200` finds everything with `1200` |
| Plural or other word | 4 | `couches`, the product says "sofa" |
| Typing error | 1 | `snekers` |

## 3. The ideas

| Idea | If true, I would see | Found |
|---|---|---|
| People ask by meaning, and words do not match | Long questions, with no common word | No. 13 of 14 are codes or simple words |
| The analyzer cuts the codes | `_analyze` shows two terms | **Yes:** `ab` and `1200` |
| Too few shards | Slow answers | No. 35 ms in the middle |

**Given up: vector search.** Embeddings are weak exactly where most of the errors are, with codes. It can be looked at again when word search is healthy.

## 4. The new index

- `code`: a `keyword` with a normalizer that makes small letters and removes hyphens. So `AB-1200`, `ab1200` and `AB1200` are the same
- `name`: `text` with English stemming, and a sub-field without stemming that counts double
- Synonyms on the search side: 11 rules, each from a real search with zero hits
- Typing errors: a second search with `fuzziness`, only if the first found nothing
- `dynamic: strict`, 1 primary shard with 1 copy. So 2 shards, and no longer 10

## 5. The rebuild

| Step | Way back |
|---|---|
| 1. Create `products_v2` with mapping, without copies, refresh off | Delete it |
| 2. The worker writes each change to both indexes, and notes each delete | Setting off |
| 3. `_reindex` with `op_type: create` and `conflicts: proceed`, at 4,000 per second: 800 seconds, or 13 minutes and 20 seconds | Delete `products_v2` |
| 4. Refresh and one copy on, wait for green | |
| 5. Compare | |
| 6. Switch the alias `products` in one call | The same call, reversed |
| 7. Delete `products_v1` after 14 days | Snapshot |

At about 12 changes per second, 9,600 products changed during step 3. They were already in the new index with the newer value, so `op_type: create` left them alone.

**Step 5 found a mistake.** Old: 3,200,000 products. New: 3,200,014. During the copy, 14 products were deleted. The delete reached the new index **before** the old document was copied there, so it deleted nothing, and the copy then brought the product back. We repeated the deletes from the list of step 2. After that, both counts were equal, and a comparison of 2,000 random products showed no difference.

## 6. The result

| | Before | After |
|---|---|---|
| Good hit in the first 3 | 46 of 60 | 57 of 60 (95%) |
| Codes | 0 of 9 | 9 of 9 |
| Other words | 0 of 4 | 3 of 4 |
| Typing error | 0 of 1 | 0 of 1 |
| Middle answer time | 35 ms | 14 ms |
| Searches that became worse | | 1 |

46 + 9 + 3 - 1 = 57. The one that became worse is `glasses`: with stemming, drinking glasses are now above sunglasses. Sales decided to accept it, and a new rule is on the list. `snekers` still fails, because three unrelated products match it exactly.

## 7. The report

> **Cause:** the automatic mapping cut product codes, and the words of customers were missing.
> **Proof:** 60 rated searches before and after, and the output of `_analyze`.
> **Done:** new index `products_v2`, live since Tuesday. **Way back:** one call, possible until the 14th day.
> **Not done:** vector search.
> **Not checked:** searches in Spanish. There were only 4 in the log.

## What to notice

- Comparing the counts found the 14 deleted products. Without it, customers could have ordered them.
- The one worse search is in the report. An average would have hidden it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
