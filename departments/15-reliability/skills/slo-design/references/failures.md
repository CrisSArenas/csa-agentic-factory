# SLO failures

## A. Green, and users are angry

| Cause | How to see it |
|---|---|
| Measured in the program. When it is dead, it counts nothing | Load balancer against program: different numbers of requests |
| 200 with an error text inside | Samples of answers. Business number: orders each minute |
| Only speed of the **server**. The page needs 6 more seconds in the browser | Measuring at real users |
| One customer is completely down | The same number for each customer |
| One way is not in it: "forgot password" | Complaints of the last quarter, one by one: would the number have seen it? |
| An outer system swallows them: DNS, CDN | Test from outside |
| Retry hides errors | Count the first attempts too |

## B. Red, and nobody notices

- Robots and scanners make 404 and 500.
- The goal is stricter than users need. Lower it. That is not a shame.
- Visitors who leave early (499) count as errors. Sometimes right (too slow), sometimes not.
- A health check counts as a request: that makes it **greener** too.

## C. The number jumps or is missing

- No requests: 0 / 0. Define: no requests = good.
- Limits of the histogram do not fit: the goal is 800 ms, and the limits are 500 and 1,000.
- After a release, the metric has a new name. Alarm for "no data".
- Counters begin at 0 after a restart: use `rate`, and not differences by hand.
- An average of percentages. 100% of 10 requests and 50% of 10,000 are not 75%. First add the events, then divide.

## D. The budget is empty, and nothing happens

The most frequent failure. Causes:

| | |
|---|---|
| Nobody has signed the rule | Bring product and technology to one table, in a quiet week |
| The rule is too hard ("nothing is released") | Steps: 50%, 25%, 0 |
| The release **is** the repair | Allowed. Write it into the rule |
| One fault of somebody else has eaten it | It still counts. Users don't care. But the task is: depend less on them |
| The boss makes an exception each time | Then the goal is wrong. Ask openly for another one |

## E. The budget is never used

For a year 99.99 reached, with a goal of 99.9. Nice? Then: release more often, make tests of failures in production, save money for copies, or others already rely on 99.99 without your promise. Google is known to switch off an inner service on purpose for a while, so that nobody does.

## F. Gaming

Planned work is declared for everything. Errors become 4xx. Slow requests are broken off before the limit. If people are paid by this number, they will find ways. It is a tool for decisions, and not a school mark.

## G. Too much

Each of the 40 services has five goals, in a large table. Nobody knows which one matters. Back to the ways of the user: login, find, buy. Inner services get a goal only when two **teams** need an agreement.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
