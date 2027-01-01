# Example: "We need more partitions"

*Made up. The arithmetic is real.*

## 1. The request

> "The topic `orders` has 12 partitions, and the lag is at 900,000. Please raise it to 48. It is urgent."

## 2. Two measurements, 5 minutes apart

```
$ python scripts/lag_compare.py one.txt two.txt --minutes 5
```

| Partition | Position moved | New events | Lag |
|---|---|---|---|
| 0 to 6, 8 to 11 | about 7,500 each | about 7,500 each | below 200 each |
| **7** | **0** | 7,400 | **898,000** |

Eleven partitions are healthy. One stands still. More partitions would repair nothing. They would even do harm: events of the same order would go to another partition, and their order would break.

Since when? 898,000 / 7,400 = 121 measurements of 5 minutes = about 10 hours. So since about 4:15 in the morning.

## 3. What is at this place?

The log of the consumer, every 30 seconds:

```
ERROR offset 51882014 partition 7: cannot parse amount "1.299,00"
```

One event has an amount with a comma. A new partner shop sends it. The program throws an error, is started again, reads the same event, and throws the same error. For ten hours.

## 4. What is in danger?

Retention is 24 hours. The oldest waiting event is 10 hours old. So there are 14 hours left. After that, orders would be lost.

**First action,** with a yes from the owner: retention of this topic to 72 hours. Now nobody has to hurry, and hurry makes mistakes.

## 5. Options

| Option | For | Against |
|---|---|---|
| 48 partitions | | Does not help, and breaks the order |
| Move the position one further, by hand | 2 minutes | This order is lost if nobody writes it down. The next one comes tonight |
| **Dead letter topic, after three tries** | The line never stops again, and nothing is lost | Half a day of work |

We did both: the event was first copied to a file with topic, partition and offset. Then the position was moved by one, while the group was stopped. In the afternoon, the dead letter topic was ready.

## 6. Catching up

The consumer can do 60 events a second for one partition, and 25 new ones come in:

```
898,000 / (60 - 25) = 25,657 s = 7.1 hours
```

Too long, because the warehouse waits. The slow step is one call to the database for each event. With packages of 200 in one transaction, we measure 850 events a second:

```
898,000 / (850 - 25) = 1,088 s = 18 minutes
```

More speed came from the **program**, and not from Kafka.

## 7. The result

| | Before | After |
|---|---|---|
| Lag of partition 7 | 898,000 | below 100 |
| Speed for one partition | 60 | 850 events a second |
| One bad event | Stops 1 of 12 of all orders | Goes to the side in 3 seconds, with an alert |
| Partitions | 12 | 12 |

The bad order was corrected with the partner, and sent in again from the dead letter topic.

## 8. So that it does not come back

- The partner's events pass a schema check **before** they enter the topic
- An alert for lag in **time**: older than 15 minutes, for each partition
- An owner for the dead letter topic, and a look at it each day at 10

## What to notice

- The sum of the lag hid the story. The table by partition told it at once.
- The first action was neither the repair nor the cause. It was to win time.
- 12 partitions x 850 = 10,200 events a second are now possible. The load is 300. Nobody spoke of 48 again.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
