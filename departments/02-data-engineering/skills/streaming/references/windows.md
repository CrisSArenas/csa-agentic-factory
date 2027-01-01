# Counting over time

"Orders per minute" sounds simple. Which minute, if the event from 10:14 arrives at 10:17?

## Kinds of windows

| | | For |
|---|---|---|
| Fixed | 10:00 to 10:05, 10:05 to 10:10 | Reports |
| Sliding | Last 5 minutes, new each 30 s | Alarms |
| Session | Until 30 min of silence | Visits, trips |

## How long to wait?

The **watermark** says: "I believe that everything until 10:10 is here". Too early: late ones are missing. Too late: nobody gets a number.

Measure it, do not guess: distance between `occurred_at` and arrival, for a week.

```
50%   0.4 s     95%   3 s     99%   41 s     99.9%   22 min     max   3 days
```

With a wait of 1 minute, you have 99 of 100. For the others, choose:

| | |
|---|---|
| Correct it | Number is sent again, readers must be able to replace it |
| Aside | Counted separately, added by night with a batch |
| Ignore | Only if somebody from the business has said it |

Most sensible for many: quick number live, and the **right** one by batch the next morning. Say at each number which one it is.

## Clocks of others

Telephones go wrong, by minutes and by years. `occurred_at` in the future pushes the watermark forward, and all others are "too late". Therefore limit: more than 5 minutes in the future = take the time of arrival, and mark it.

A part without events holds everything up, because its watermark does not move. Set "idle after N seconds".

## Joining two streams

Order and payment arrive at different times. Keep both for a while: how long? Afterwards: without a partner aside, and look what it is. Memory = events per second x time x size. 2,000 x 3,600 s x 500 bytes = 3.6 GB for an hour. Calculate it before.

Stream with a table (event with customer data): value of **now**, or of the time of the event? Like in `data-model`, history.

## State

All that it must remember lies in the store of the program, with a picture (checkpoint) each minute or so. Ask: how large does it get, when is it tidied up (time limit for **each** key!), how long does it take to be back after a crash?

## Do you need a stream processor?

| | |
|---|---|
| One event, one effect | Simple consumer. No framework |
| Counting in windows, a few | Database with `GROUP BY`, each minute |
| Large state, joins, many windows | Flink, Kafka Streams, Spark Structured Streaming |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
