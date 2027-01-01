# Example: one in two thousand

*Made up. The arithmetic is real.*

## 1. The complaint

> "Sometimes the payment shows an error. If you try again, it works. We cannot repeat it."

The graph shows 0.05% of errors. That sounds like nothing. With 900,000 requests a day, it is 450, and 31 of them while paying.

## 2. Who writes the error?

The page comes from the load balancer, code 502. In the log of the application: **nothing**. It has never seen these requests.

| Theory | If true, I would see | Found |
|---|---|---|
| The application crashes | Restarts, errors in its log | No |
| A release | Times that fit | No, all day long |
| One bad server | All from one address | No, evenly from 6 |
| A closed connection is used again | "connection reset", and more with **little** traffic | **Yes** |

The last one is the key. At night, the share is 0.3%, and at noon 0.02%. An overload would be the other way round.

## 3. The line with the times

```
client -> load balancer (keeps 60 s) -> application (Node.js, keeps 5 s)
```

The balancer keeps a connection for 60 seconds, to use it again. The application closes it after 5 seconds. Mostly, the balancer notices. But if a new request leaves in the same moment in which the "closed" arrives, it falls into the gap. The balancer does not repeat it, because it is a payment. That is right.

At noon, a connection is almost never quiet for 5 seconds. At night, all the time. That explains the curve.

## 4. Options

| Option | For | Against |
|---|---|---|
| The balancer repeats each request | The error disappears | Payments could be made twice |
| The balancer keeps only 4 s | Also possible | Many more new connections, each with encryption |
| **The application keeps 75 s** | The order is right again | None. One line |

And with that framework, a second limit: the time for the headers must be higher than the one for keeping, 80 s. It is in its documentation. Without it, the fault would have come back in another form.

## 5. Proof

First on **one** of 6 servers, for 24 hours:

| | Requests | 502 | Share |
|---|---|---|---|
| 5 old ones | 750,000 | 381 | 0.051% |
| 1 new one | 150,000 | 0 | 0% |

With the old share, we would have expected 150,000 x 0.00051 = 76. Zero instead of 76 is not luck. Then all of them.

## 6. While we are here: the four tests

| Test, under load | Errors before | After repair |
|---|---|---|
| Release of a new version | 212 | 0 (draining 30 s, and a wait of 10 s before the stop) |
| Kill one server hard | 1,940 in 30 s | 640 in 10 s (check each 5 s and 2 failures, and not 10 s and 3) |
| Make one server slow, 8 s for each answer | **every sixth user waits, without an alarm** | It is taken out after 20 s (passive check for slow answers) |
| The database slow for a minute | All 6 out, page dead | All stay in, slow answers, but no failure |

The last line had been the most dangerous one. The check asked the database. One slow minute there had become a complete failure here.

## 7. What stays

- The line with the times is in the repository, beside the configuration. A test in the build compares both values
- Alarm by **share** of errors while paying, and not by the average of all
- The four tests, each quarter

## What to notice

- "Cannot be repeated" was true for the people, and not for the statistics.
- More errors at night than at noon: that one fact removed half of the theories.
- The tempting repair, repeating, would have charged some customers twice.
- 0.05% was hiding a much larger danger, which only the tests showed.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
