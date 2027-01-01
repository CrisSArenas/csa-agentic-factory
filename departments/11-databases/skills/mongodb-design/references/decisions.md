# Decisions in MongoDB design

## Embed, reference, or a bit of both?

| Form | Choose it when | What you pay |
|---|---|---|
| **Embed** the whole list | Read together, short, and with a natural limit: the lines of an order, the addresses of a person | Every read loads all of it. Every change touches the large document |
| **Reference**: own collection with the id of the parent | The list can grow without end, or the items are used alone | A second query or a `$lookup`. Nothing stops a reference to a deleted parent, because MongoDB has no foreign keys |
| **Subset**: the last 3 to 10 items inside, all of them outside | The page shows only the newest ones | Two writes. The inside list needs a fixed limit with `$push`, `$each`, `$sort` and `$slice` |
| **Copied fields**: for example, the customer name inside the order | It is read often and changes rarely, or must show the old value | A change must reach all copies. Decide first if it even should |
| **Bucket**: one document for one device and hour | Many tiny measurements | More complex queries. For time data, look at time series collections first, because they do this by themselves |

Two questions settle most disputes:

1. *"How long is this list for the worst customer in three years?"* Multiply by the item size.
2. *"If the copy is one hour old, who notices?"* If the answer is "an invoice", do not copy, or copy on purpose as a historical value.

**Price of a wrong choice.** From embedded to referenced is a migration with double writes. From referenced to embedded is mostly a new read model. So when you are really unsure, and the list has no natural limit, start with a reference.

## Which index?

```
Query: status = "open", createdAt > X, sorted by priority
Equality: status   Sort: priority   Range: createdAt
Index:    { status: 1, priority: -1, createdAt: 1 }
```

| Situation | Choose | Reason |
|---|---|---|
| The range returns a few documents out of millions | Range before sort | Sorting 50 documents in memory costs almost nothing |
| Most documents are never searched, such as closed ones | Partial index with a filter | It is smaller. The query must contain the filter, or the index is not used |
| Unique, but only when the field exists | Partial unique index | More exact than a sparse index |
| Field names differ per document | Array of `{k, v}` pairs with one compound index | One index instead of a hundred |
| Two arrays in one index | Not possible | A compound index may contain at most one array per document |
| An index looks unused | `hideIndex`, wait a full business cycle, then drop | A hidden index is still updated, so you can bring it back at once. A dropped one must be built again |

Limits: 64 indexes for a collection, 32 fields in one index. If you come near 64, the collection does too many jobs.

## Transaction, or a better document?

| Question | Answer |
|---|---|
| Can all changed fields live in one document? | Then do that. One document is always changed completely or not at all |
| Must two documents change together, and is a short wrong moment harmful, such as money? | Use a transaction, short, with a retry |
| Is a delay of seconds harmless? | Write an event in the same document or transaction, and let a worker do the rest. It must be safe to run twice |

A transaction must end within one minute by default. A rule of thumb: if it touches more than a few hundred documents, or waits for another service, the design is wrong.

## Which shard key?

Score each candidate before you argue about it.

| Test | Question | If it fails |
|---|---|---|
| Cardinality | Are there many different values? | The number of values is the largest number of chunks. Seven continents use at most seven shards |
| Frequency | Does one value hold a large part of the data? | That part cannot be split. Add a second field |
| Direction | Does it always go up, like a date or an ObjectId? | All inserts go to one shard. Hash it, or put another field first |
| Targeting | Do the frequent queries contain it? | Each of them asks all shards |

| Candidate for orders in a system with many tenants | Result |
|---|---|
| `tenantId` | Good targeting. Fails on frequency if one tenant is huge |
| `createdAt` | Fails on direction |
| `_id`, hashed | Even. But "all orders of a tenant" asks every shard |
| `{ tenantId: 1, _id: 1 }` | Often the best. A large tenant can be split, and tenant queries stay on few shards |

Resharding is possible since 5.0, but it is a project. Writes stop for up to two seconds, it takes at least five minutes, and each receiving shard needs free space of `(data + indexes) x 2 / number of shards`. For 900 GB of data and 100 GB of indexes on 4 shards, that is 500 GB each. Adding a field at the end of the key with `refineCollectionShardKey` is much lighter.

## How strict is the validator?

| Setting | Use it for |
|---|---|
| `validationLevel: "strict"` with `"error"` | New collections. This is the default |
| `"moderate"` | Old collections with known bad documents that you cannot repair yet |
| `"warn"` | The first days of a new rule. It only writes to the log |
| `"constraint"`, from 9.0 | You want a promise that **every** document is valid. Setting it scans the collection, and fails if one document breaks the rule |

Validate types, required fields and allowed values. Leave business rules in the application, where the error message can help the user.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
