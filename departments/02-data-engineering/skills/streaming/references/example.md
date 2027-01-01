# Example: where is my parcel?

*Made up. The arithmetic is real.*

## 1. Wish

Customers shall see their van live. 300 vans, each sends its position every 5 seconds: 60 events a second. 9 hours: 1.94 million a day.

Does somebody act within seconds? The customer goes to the door. Yes, but: 10 seconds is enough.

## 2. First build

Van -> queue -> consumer writes the position -> page asks. Ready in two days. On the third day: "The van jumps back!" And: "It stood still in the tunnel, and then drove through the river."

## 3. Look at the real events

A day, distance between `occurred_at` and arrival:

| | |
|---|---|
| 50% | 0.6 s |
| 95% | 4 s |
| 99% | 3 min |
| max | 2 h 10 (garage in the cellar) |

After a tunnel, the device sends **everything it has saved at once**, and the newest first. Consumer writes them one after the other: van jumps back.

Two devices have a clock that goes wrong: +7 minutes, and "1 January 1970".

## 4. Promise

Newest position on the page, 95% under 10 seconds. If older than 2 minutes: the page says "last seen 10:14", and no position is invented. Nothing may be lost for the route of the day (wages!), but that may be ready in the evening.

So two consumers, with different promises, from one stream.

## 5. Built

**Live**: key = van. State instead of adding, only if newer:

```sql
UPDATE vans SET lat = :lat, lon = :lon, seen_at = :t
WHERE van_id = :v AND seen_at < :t AND :t < now() + interval '5 minutes';
```

Late, double, wrong order: solved by one condition. 1970: is never newer. +7 minutes: refused, and the van is reported to the workshop.

**Route**: all events with `event_id` unique, into a table by day. In the evening batch: kilometers. Waits until 23:00, and repeats the last 3 days, because of the cellar garage.

## 6. Break it

| | |
|---|---|
| Same 10,000 twice | Live equal. Route: 0 new rows |
| Shuffled | Live: last position right |
| Consumer killed | 3 s gap, goes on |
| Stand still for an hour | 216,000 waiting. Out 2,000 a second: 1,940 to spare. 1 min 51 s |
| Event with text instead of numbers | Aside, others go on |
| 5% broken | Stops, alarm |
| No event from any van for 2 min | Alarm. Was the mobile network, in the second week |

60 x 3,600 = 216,000. 216,000 / 1,940 = 111 s. Yes.

## 7. And what it did not become

Proposed: a cluster for stream processing, with windows and state. For 60 events a second. Instead: a queue, two small programs, a database that was there. Costs a month: 70 instead of about 1,100.

Look again if: more than 2,000 events a second, or somebody wants to calculate across vans live.

## 8. After a month

Calls "where is my parcel?": 640 a week -> 210. Wages: three drivers had complained about kilometers for a year. They were right: the old system lost the tunnels. 4% too little.

## What to notice

- One day of real distances decided about everything.
- "Only if newer" replaced three clever mechanisms.
- Two promises, two consumers. The wage needs no speed, and the map needs no completeness.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
