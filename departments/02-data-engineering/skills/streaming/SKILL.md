---
name: streaming
description: "Builds event pipelines that stay right when events come twice, late, in the wrong order or broken: event shape with id and time, keys for order, safe repeats, windows and waiting, side queue, lag alerts and a practised replay. Use for live tracking, fraud checks, queues between services, change data capture, counting in windows, duplicate or missing events, a growing backlog, or to decide whether batch would do."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Streaming

In a file, everything is there. In a stream, nothing is ever finished: the next event may belong to yesterday, come twice, or be unreadable. Whoever builds as if events came once, in order and at once, gets numbers that are nearly right, and nobody can say why. So the first question is: does somebody **act** within seconds? If not, take a batch every five minutes. It is a tenth of the work.

## When to use

- Somebody, or a program, acts within seconds: fraud, live position, alarm
- Services pass on what has happened
- Changes of a database shall flow elsewhere
- Events are missing, double, or the backlog grows

Kafka in depth: `kafka-design`. Batch: `build-pipeline`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading with an own consumer group | Resetting the place of a group in production |
| Trying in a test topic | Deleting topics, shorter keeping, a replay into real systems |

A replay sends everything again: mails, payments, bookings. Look first who listens.

## Steps

### 1. The promise

How fast (95 of 100), how much at the peak, what may be lost (mostly: nothing), and what happens if it stands still for an hour?

### 2. What is an event?

Something that **has happened**, in the past tense: `order_paid`. Not a command, not a whole database row without meaning.

```json
{"event_id": "01J...", "type": "order_paid", "version": 2,
 "occurred_at": "2026-05-04T10:15:00.120Z", "sent_at": "2026-05-04T10:15:00.480Z",
 "order_id": "o_417", "amount_cents": 1990, "currency": "EUR"}
```

### 3. Order

Only guaranteed within a part (partition), so for one key. What must stay in order? Mostly: by order, by account. That is the key. Look out for one giant customer.

### 4. Everything can come twice

Build so that it does no harm: unique `event_id` in the target, or "set to" instead of "plus". [Repeats](references/twice.md).

### 5. Two times

`occurred_at` for numbers, arrival for watching. Measure the distance in reality: how many come later than a minute, an hour, a day?

### 6. Windows and waiting

How long do you wait for late ones before you say a number? What with later ones: correct, aside, ignore? Someone from the business decides. [Windows](references/windows.md).

### 7. Cannot be read

After a few tries: to the side, with the error, the place and the original. Go on. Alarm. And a way to bring it back in.

### 8. Saving and the mark

First write the result, **then** move the mark. Otherwise things get lost when it dies between the two.

### 9. Watch

Age of the oldest event that is not done yet (better than the number), errors, side queue, and "nothing came for 10 minutes".

### 10. Practise

Kill it in the middle. Send the same 1,000 twice. Stand still for an hour, and catch up. Replay from yesterday into a side table: equal?

## Done when

- The same events twice: same result
- An hour of standstill: catches up, nothing is missing, known how long it takes
- A broken event holds up nobody
- A replay was done

## Common mistakes

- A stream for a report that is read on Mondays.
- "Exactly once" believed, up to the last step into another system.
- Time of arrival taken for the number.
- New form of the event without a version.
- The mark is moved, then it is worked on.

## Files

| Open | When |
|---|---|
| [references/twice.md](references/twice.md) | Duplicates, losses, database and event together |
| [references/windows.md](references/windows.md) | Counting over time, late ones, joining streams |
| [references/failures.md](references/failures.md) | Backlog, stuck, missing, wrong |
| [references/example.md](references/example.md) | Live position of 300 vans |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
