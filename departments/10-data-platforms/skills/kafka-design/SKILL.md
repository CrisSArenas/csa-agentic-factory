---
name: kafka-design
description: "Designs, reviews and repairs Apache Kafka: topics, keys, partitions, ordering, delivery guarantees, consumer groups, lag, schema changes, retention, dead letters, security and KRaft clusters. Use when someone plans a topic or event stream, asks how many partitions, sees consumer lag, constant rebalancing, CommitFailedException, NotEnoughReplicas, duplicate or lost messages, or moves to Kafka 4 or the new consumer protocol."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Kafka design

A topic is easy to create and hard to change. The key, the number of partitions and the shape of the events stay for years, because others build on them. So spend your time on these three, and use the defaults of the client for most of the rest.

## When to use

- A new topic, a new consumer, or a review before production
- Lag, duplicates, lost or unordered messages, endless rebalancing
- A plan for schema changes, retention, access or the upgrade to Kafka 4
- Not for the logic of windows and late events. Use `streaming`
- Not when one program sends work to another a few times per minute. A table or a simple queue is cheaper to run

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `kafka-topics.sh --describe`, `kafka-consumer-groups.sh --describe`, `kafka-configs.sh --describe`, `kafka-acls.sh --list`, `kafka-metadata-quorum.sh describe` | Create, alter or delete topics. **Partitions can be added, never removed** |
| `--reset-offsets` without `--execute`. It only shows the result | `--reset-offsets --execute`, lower retention (it deletes data), new rights, broker settings |

Reading messages shows real data. Ask before you print the content of a topic with personal data. Joining the group of a running consumer takes partitions away from it, so test with a group name of your own.

## Steps

### 1. Ask if it must be Kafka

Good reasons: several independent readers, replay of old events, high volume, order for each key. If none is true, say so.

### 2. Write the contract of the topic

One event is one **what that happened**. Then: owner, key, order needed or not, events per second (normal and peak), size, who reads, how long it must stay, personal data yes or no. One table for each topic.

### 3. Choose the key

Order exists only **inside one partition**, and the key chooses the partition. So the key is the thing whose events must stay in order, such as the order number or the account.

- Is one key much busier than the others? Then one partition is hot, and more partitions do not help.
- No order needed? Then no key. The producer spreads the events.

### 4. Choose the number of partitions

Calculate two numbers and take the larger one:

```
by volume:    peak MB per second / MB per second that one partition carries (measure it)
by consumers: peak events per second x seconds of work for one event
```

Example: 400 events per second x 0.05 s = 20. Add room for growth and for catching up after a stop, so 30 or 40. More partitions later means that **the same key moves to another partition**, and the order breaks at that moment. See [decisions](references/decisions.md).

### 5. Make it safe against loss

Three settings belong together: replication factor **3**, `min.insync.replicas` **2**, `acks=all`. Only the last is a default. New brokers create topics with **one** copy and one partition, and they create them even by a typing error (`auto.create.topics.enable`). Change these defaults first.

### 6. Decide about duplicates, honestly

- The producer repeats safely by default (idempotence). This covers its own retries, and not your program that sends twice.
- The consumer: process first, commit after that. Then a crash means a **repeat**, and not a loss.
- So the last step must accept repeats: a unique event id in the target, or a write that replaces.
- "Exactly once" works from Kafka to Kafka, with transactions. An email, an API or another database is outside. There you need the id again.

### 7. Plan for the bad event

One event that cannot be read stops its partition, and everything behind it waits. Decide now: how many tries, then to a dead letter topic with the error, source topic, partition and offset. And decide **who** looks at it, and how an event comes back. A dead letter topic without an owner is a slow way to delete data.

### 8. Set how long it stays

Retention must be longer than your longest outage plus the time to catch up. The default is 7 days. For "the latest state of each key", use compaction. Remember that deleting needs an event with a null value.

### 9. Close the doors

Security is **off** by default: no login, no encryption, no rights. For production: `SASL_SSL` or mutual TLS, an authorizer, one identity for each program, and rights only for its topics and its group. Kafka does not encrypt data on the disk.

### 10. Prove it

- Stop a consumer in the middle, and start it again. No event is missing, and a repeat does no harm.
- Stop one broker while you write. The producer continues.
- Send a broken event. It arrives in the dead letter topic, and the next one is processed.
- Measure how fast the group catches up after 30 minutes of standstill.

## Lag in two minutes

Take the output of `--describe` twice, some minutes apart:

```
python scripts/lag_compare.py one.txt two.txt --minutes 5
```

One number says little. What counts is the direction, and if it is one partition or all. Then open [failures](references/failures.md), part A.

## Done when

- The contract exists, and the owner of each reader has seen it
- Key and partitions have a calculation, and not a feeling
- The four tests of step 10 were done, with the results
- Lag, partitions without enough copies, and the dead letter topic have an alert that reaches a person

## Common mistakes

- Adding partitions against lag, when the consumer does not progress at all.
- Committing first and working after that. Each crash then loses events.
- `auto.offset.reset=latest` for data that must be complete.
- Believing that a group with more members than partitions is faster. The rest is idle.
- Sending the whole customer record in every event. Everybody then stores personal data.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You choose keys, guarantees, a group type, schema rules or retention |
| [references/failures.md](references/failures.md) | You have lag, an exception, or messages that are lost or repeated |
| [references/example.md](references/example.md) | You want to see a case of lag from start to end |
| `scripts/lag_compare.py` | You have two saved outputs. Reads files, no connection |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
