# Kafka failures: sign, cause, proof, repair

## A. Lag

First two measurements, some minutes apart (`scripts/lag_compare.py`). Then find your line:

| What moves? | Cause | Repair |
|---|---|---|
| The committed position stands still on **one** partition, and the others run | One event that always fails, and is tried again forever | Look at the log for this offset. Send it to the dead letter topic, and continue |
| It stands still on **all** partitions, and there are members | The consumer waits for a slow system, or it starts a rebalance again and again (part B) | Look at the slowest step: database, API |
| No members in the list | The program is down, or uses another group name | Start it. Check the name in the configuration |
| All partitions move, and the lag still grows | It is too slow for this load | Measure the seconds for one event. Work in packages, or in parallel **inside** the consumer, and then more members, up to the number of partitions |
| One partition has most of the lag | One busy key | More partitions do not help. Split this key, or handle it separately |
| The lag jumps up each night, and goes down again | A batch job sends all at once | Fine, if it is gone before somebody needs the data |

**Time counts, not the number.** 100,000 events can be 10 seconds or 3 hours of work. Calculate lag / events per second.

**How long until it has caught up?** Lag / (speed of the consumer - speed of new events). Example: 1,200,000 / (900 - 400) = 2,400 s = 40 minutes. If the two speeds are equal, it will never catch up.

**Is data in danger?** If the lag in time comes near the retention, raise the retention **now**, with a yes from the owner. Everything else can wait.

## B. Endless rebalancing

- **Sign:** members join and leave all the time. The log says `CommitFailedException`, or that the time between two polls was longer than `max.poll.interval.ms`.
- **Cause:** the work on one package takes longer than 5 minutes (default). Kafka thinks that the consumer hangs, and gives its partitions to others. They do the same work again, and also need too long.
- **Prove:** time for one package = `max.poll.records` (500) x seconds for one event. 500 x 0.8 s = 400 s, and that is more than 300.
- **Repair:** fewer records for each poll, or quicker work. Raise the interval only if one event really needs that long.
- **Other causes:** new members at each release. Use the new group protocol, or cooperative rebalancing, and fixed member ids. See [decisions](decisions.md).

## C. Events twice

| Cause | Prove | Repair |
|---|---|---|
| The consumer died after the work, and before the commit | Doubles around the time of a restart or a rebalance | Normal. The target must accept repeats: a unique id, or a write that replaces |
| The producing program sent twice | Different offsets, same business id | The app tried again. Give each event an id when it is **born**, and not when it is sent |
| Somebody set the position back | Doubles in one large block | Ask who ran `--reset-offsets` |

## D. Events are missing

| Cause | Prove | Repair |
|---|---|---|
| The position is committed before the work | A crash, and exactly the last package is missing | Work first, and commit after that. No automatic commit with slow or parallel work |
| The group was away too long, and retention deleted the events | `OffsetOutOfRange` in the log, or the committed offset is smaller than the first one | Load the gap from the source. Then a longer retention, and an alert for lag in **time** |
| A new group begins at the end | `auto.offset.reset=latest` (default) | `earliest` for data that must be complete |
| The group was without members for more than 7 days, and its positions are gone | `offsets.retention.minutes` is 10,080 by default | Set the position by time, and make sure that repeats do no harm |
| The producer did not look at the result | No error handler around sending | Handle the error, and call `flush` before the program ends |
| Compaction removed older events of a key | `cleanup.policy=compact` | That is what it does. For a full history, use `delete` |

## E. Out of order

- Same key, and still wrong? The number of partitions was changed, or two programs send the same key.
- The producer setting for idempotence was switched off, with several packages on the way at the same time.
- The consumer works in parallel, and does not keep the order for each key. Use one line of work for each key.
- Events went through a retry topic. Everything that came later has overtaken them. If order matters, stop the **key**, and not only the event.

## F. Sending fails

| Error | Meaning | Repair |
|---|---|---|
| `NotEnoughReplicas` | Fewer copies are alive than `min.insync.replicas` asks for | A broker is missing. Repair it. Lowering the number is a decision against safety |
| `RecordTooLarge` | Above about 1 MB (default) | Put the large part into object storage, and send only the address |
| `TimeoutException` while sending | The buffer is full, or no broker answers | Network, or a broker with too much work |
| `UnknownTopicOrPartition` | Typing error, or no right to see it | Create topics on purpose. Switch off automatic creation |
| `TopicAuthorizationFailed` | No right for this topic | Add exactly this right, and not `*` |
| `SerializationException` at the consumer | Somebody changed the shape of the events | Part G |

## G. A change of shape breaks the readers

- **Sign:** all consumers stop at the same offset, just after a release of the producer.
- **Now:** the producer goes back to the old version. The bad events go to the dead letter topic.
- **Then:** a schema registry that **refuses** such a change, as a check in the build of the producer. Add fields only with a default. Never change the meaning of a field. Use a new one.

## H. The cluster

| Sign | Look at |
|---|---|
| Partitions without enough copies, and it stays | A slow or dead broker, or a full disk |
| A disk is full | Which topic? Retention by time **and** by size. Never delete files by hand |
| One broker has much more load | The leaders are not spread evenly, or one partition is hot |
| No controller, or a change each minute | The controller nodes: network, slow disks. Their majority must live |
| Everything is slow, and the disks are quiet | The quota of a client, or the network |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
