# When the stream stands still or lies

## The backlog grows

```
in per second  >  out per second   ?
```

| Look | Repair |
|---|---|
| One part is far behind, others not | One key is too large, or a broken event is stuck there |
| All behind | Too slow: what does it wait for? Mostly one database call for each event. In bundles of 500 |
| More consumers do not help | There are at most as many as parts |
| Since the release | Back |
| It is thrown out again and again | Work takes longer than the allowed time. Smaller bundles |

How long to catch up? In 800 a second, out 1,000: only 200 to spare. An hour of standstill = 2.9 million = **4 hours**. Plan at least twice as fast as the peak.

## Something is missing

Count at both ends, by hour and by `occurred_at`. Then:

1. Not sent? Program died before sending, error swallowed. Outbox
2. Was kept too short, and the consumer stood still for longer
3. Mark moved before working
4. In the side queue, that nobody looks at
5. New group began at "newest" instead of "oldest"
6. Filtered: new type that nobody knows

## Too much

Doubles: see [twice](twice.md). Or a second copy of the program runs with its **own** group name, each one does everything.

## One broken event blocks

Try 3 times, then aside, go on. But: with order by key, all later ones of this key are then wrong without it. Decide: hold this key, or go on.

If **all** go aside, it is no broken event, it is a fault. Stop at more than 5% a minute, otherwise one million lie in the side queue.

## Form has changed

New field: readers ignore unknown ones. Field gone or renamed: new version, both for a while. A registry checks it before it goes out. And old events in the log still have the old form, for a replay: readers must know both.

## Strange order

Key changed, number of parts changed (the same key is now elsewhere), sent from two places, tried again. Do not rely on it: "only if newer".

## Replay

1. Who listens? Switch off effects to the outside
2. Own group, own target
3. Compare with the real one
4. Exchange
5. Load: it runs as fast as it can. Limit it, so that the database survives

Setting back the mark of the **real** group at noon: then mails go out to everybody again.

## It was not worth it

Three people look after Flink, for a report at 7:00. Measure: who looks at it within the first minute? Nobody? Batch.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
