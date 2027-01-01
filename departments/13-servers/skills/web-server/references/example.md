# Example: 502, but only sometimes

*Made up. The arithmetic is real.*

## 1. The complaint

> "Customers sometimes get 'Bad Gateway' at checkout. When they press again, it works. We have restarted nginx twice."

One program (Node), nginx in front, one server.

## 2. How often, and where?

```
$ awk '$9==502' access.log | wc -l          214
$ wc -l < access.log                        1,068,400
```

214 / 1,068,400 = 0.02%. Two in ten thousand. That sounds harmless. But by kind:

| Method | Requests | 502 | Share |
|---|---|---|---|
| GET | 1,042,000 | 0 | 0 |
| POST | 26,400 | 214 | **0.81%** |

Only POST! And POST is the checkout. Every 123rd one.

Why only POST? nginx tries a failed GET a second time by itself, and nobody notices it. It does not repeat a POST, because then somebody could pay twice. So GET has the same problem, **hidden**.

## 3. The error log

```
upstream prematurely closed connection while reading response header from upstream
```

| Theory | If true, I would see | Found |
|---|---|---|
| The program crashes | Restarts in its log | 0 |
| Memory | Killed process | No |
| Too slow | 504, and times near the limit | All are 502, after 0.001 s |
| The connection was closed before | Very short times, and only on **reused** connections | Yes |

0.001 seconds! The program has not even looked at the request.

## 4. Who hangs up?

```
nginx:   upstream keepalive, connection may rest for 60 s
Node:    server.keepAliveTimeout = 5000   (the default: 5 s)
```

The story of a failed request:

```
0.000 s   last request on this connection is ready
5.000 s   Node: "nobody is asking", and closes
5.0005 s  nginx sends a POST on the same connection, before the news has arrived
5.001 s   Node: "I don't know this connection". 502
```

It happens only if the pause is nearly exactly 5 seconds. That is why it is so seldom, and why it happens at quiet times more often. In the log: 71% of the 502 between 22:00 and 7:00, with 18% of the traffic. That fits.

A restart never could have helped.

## 5. The repair

The one **behind** must be more patient than the one in front.

```js
server.keepAliveTimeout = 75_000;   // longer than nginx: 60 s
server.headersTimeout   = 76_000;
```

nginx stays. The other way, `keepalive` off in nginx, would work too, and costs a new connection for each request.

**Not** done: `proxy_next_upstream non_idempotent`. That would repeat the POST, and hide the fault behind double payments.

## 6. Proof

In the test environment: a script that sends a POST, waits 4.99 to 5.01 seconds, and again, 20,000 times.

| | Before | After |
|---|---|---|
| 502 | 312 | 0 |

In production after seven days: 0 of 184,000 POST.

With 0.81% before, we would have expected 184,000 x 0.0081 = 1,490. Zero is no luck.

## 7. What stays

- A table in the README of the platform: each layer, and how long it waits for a next request. Load balancer 60, nginx 60 to the program, program 75. From outside to inside, **longer**. For answer times it is the other way round: from outside to inside, shorter
- An alert for the **share of failed POST**, and not for all requests. 0.02% did not wake up anybody. 0.81% would have

## What to notice

- The average was harmless, and the checkout was not.
- The time 0.001 s told more than the error text.
- GET was ill too, and nginx hid it politely.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
