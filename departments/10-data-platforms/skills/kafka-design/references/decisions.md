# Decisions in Kafka design

Written for Apache Kafka 4.4. Managed services have other defaults and limits. Look at yours.

## What is different in Kafka 4

| Topic | Now |
|---|---|
| ZooKeeper | Gone. Only KRaft. An old cluster must first move to KRaft with a 3.x version, then to 4 |
| Consumer groups | A new protocol, ready since 4.0, on by default in the **broker**, and off by default in the **client** |
| Queues | Share groups, ready for production since 4.2 |
| Leader election | Eligible Leader Replicas, on for new clusters since 4.1. Fewer losses when several copies fail |
| Transactions | Stronger protection against events that land in the wrong transaction. Needs clients from 4.0 |

## More partitions: now, later, or not?

| Situation | Do |
|---|---|
| New topic, growth expected | Take more from the start. A factor of 2 over today's need is a rule of thumb |
| Running topic, no key or no order needed | Add partitions. Tell the consumers to use `auto.offset.reset=by_duration:...`, or the first events of the new partitions can be missed with `latest` |
| Running topic, order for each key needed | Do **not** add. Create a new topic, copy, and move the readers, then the writers |
| One hot key | More partitions change nothing. Split the key (customer **and** branch), or give this key its own topic |

Never change the partitions of the internal topics, such as `__consumer_offsets`.

## Which guarantee?

| You accept | Producer | Consumer | Price |
|---|---|---|---|
| Loss, but no repeats (measurements, clicks) | `acks=1` or `0` | Commit first, then work | Cheap, and silent losses |
| **Repeats, but no loss (normal choice)** | `acks=all`, idempotence (both default) | Work first, then commit. Auto commit off, if the work is slow or asynchronous | The target must handle repeats |
| Neither, from Kafka to Kafka | `transactional.id`, offsets in the same transaction | `isolation.level=read_committed`, auto commit off | More delay. One open transaction holds back all readers |

The default of the consumer is `read_uncommitted`. Without the change, it reads events of transactions that were cancelled.

**Writing to the database and to Kafka together** is the classic gap: one can succeed while the other fails. Write the event into a table in the **same** database transaction, and let a second process send it (an outbox), or read the log of the database.

## Classic group, new group, or share group?

| | Classic | Consumer protocol (`group.protocol=consumer`) | Share group |
|---|---|---|---|
| Who assigns | One of the clients | The broker | The broker, event by event |
| A new member | Often stops everybody for a moment | Moves only what must move | Nothing to move |
| Order for a key | Yes | Yes | **No** |
| More members than partitions | The rest is idle | The rest is idle | All work |
| One event can be confirmed alone | No | No | Yes, with a count of tries (5 by default) |
| Choose it for | Old clients, own assignment logic | New consumers | Single jobs of different length, where order does not matter |

**Moving to the new protocol:** set `group.protocol=consumer`, and restart one member after the other. The group changes without a stop, unless the old assignment logic stores its own data. Remove `session.timeout.ms`, `heartbeat.interval.ms` and `partition.assignment.strategy` from the client, because the broker decides now. The way back is the same, in the other direction. In Kafka 5.0 the new protocol will become the default.

Members that restart often: give each a fixed `group.instance.id`. Then a short restart does not move partitions. The price: when it is really dead, its partitions wait until the session time is over (45 seconds).

## How may the shape of events change?

Kafka itself does not know schemas. A registry does, and it is a separate product. The names below are those of the Confluent registry.

| Rule | You may | Who is updated first |
|---|---|---|
| `BACKWARD` (default there) | Add a field with a default, remove a field | Consumers |
| `FORWARD` | Add a field, remove an optional one | Producers |
| `FULL` | Only add or remove fields with defaults | Any order |
| `..._TRANSITIVE` | The same, compared with **all** old versions | As above |

If someone will read the topic again from the start, use a transitive rule. Otherwise only the last version is compared, and events from last year may not be readable.

A change that no rule allows (other type, other meaning) needs a new topic or a new event type, with a time when both exist. Changing the **meaning** of a field and keeping its name is the worst change, because no tool notices it.

## Delete or compact?

| `cleanup.policy` | Keeps | For |
|---|---|---|
| `delete` | Everything for `retention.ms` (7 days), or up to `retention.bytes` for each **partition** | Events |
| `compact` | At least the last value of each key | States, such as the current address |
| `compact,delete` | Both limits | States that may be forgotten |

- Compaction runs later, and never on the newest segment. So several values for one key are normal. Readers must take the last one.
- A delete is an event with the key and a null value. It stays for 1 day by default. A reader that needs longer for a complete read can miss it.
- Old data on cheap storage: tiered storage, which does not support compacted topics.
- **Personal data:** a promise to delete needs a plan. Either short retention, or keys for encryption that can be thrown away.

## Size of a cluster

Three or five controllers, separate from the brokers in production. Three survive the loss of one, five the loss of two. Copies in different zones with `broker.rack`. Disk space = MB per second x retention x copies, plus about 30% of room (a rule of thumb):

```
5 MB/s x 86,400 s x 7 days x 3 copies = 9,072,000 MB, about 9.1 TB. With room: about 11.8 TB
```

## Checked

Checked on 2026-12-31 with Kafka 4.4: [design](https://kafka.apache.org/44/design/design/), [rebalance protocol](https://kafka.apache.org/44/operations/consumer-rebalance-protocol/), [operations](https://kafka.apache.org/44/operations/basic-kafka-operations/), [KRaft](https://kafka.apache.org/44/operations/kraft/), [ELR](https://kafka.apache.org/44/operations/eligible-leader-replicas/), [transactions](https://kafka.apache.org/44/operations/transaction-protocol/), [tiered storage](https://kafka.apache.org/44/operations/tiered-storage/), [upgrade](https://kafka.apache.org/44/getting-started/upgrade/), settings of [topics](https://kafka.apache.org/44/configuration/topic-configs/), [producers](https://kafka.apache.org/44/configuration/producer-configs/), [consumers](https://kafka.apache.org/44/configuration/consumer-configs/) and [brokers](https://kafka.apache.org/44/configuration/broker-configs/), [security model](https://kafka.apache.org/44/security/security-model/), [schema evolution](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html).

Not connected to or approved by the Apache Software Foundation or Confluent.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
