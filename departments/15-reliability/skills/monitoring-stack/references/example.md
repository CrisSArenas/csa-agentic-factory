# Example: 11,400 a month became 3,100

*Made up. Prices are made up. The arithmetic is real.*

## 1. The start

22 services, a ready-made platform. The bill: 11,400 a month, and the whole system behind it costs 31,000. So 37% for looking at it. And the last fault was found by a customer.

## 2. What is in the bill?

| Line | Month |
|---|---|
| Logs, 4.1 TB | 5,300 |
| Own metrics, 890,000 series | 3,900 |
| Hosts | 1,700 |
| Traces | 500 |
| **Sum** | 11,400 |

## 3. Logs: who writes?

| Service | GB a day | What |
|---|---|---|
| `gateway` | 61 | Each request, with all headers. 40% are health checks |
| `import` | 38 | One line for each row: "row processed" |
| `auth` | 14 | Debug since a fault in autumn |
| 19 others | 24 | |
| **Sum** | 137 | x 30 = 4,110 GB |

Three services write 82%. And in the headers of `gateway`: session cookies. Everybody with a login to the logs could have taken over any customer's session. This became the first task, and not the money. Cookies out, old logs of this service deleted, all sessions ended.

| Change | GB a day after |
|---|---|
| Gateway: no health checks, no headers, 1 of 20 good requests, **all** bad ones | 3 |
| Import: one line for each file, with the number of rows | 0.1 |
| Auth: back to `info` | 1 |
| The others | 24 |
| **Sum** | 28.1 |

843 GB a month instead of 4,110. Price 5,300 x 843 / 4,110 = **1,087**.

## 4. Metrics: who asks?

A list of all metrics, against all queries in dashboards and alarms: 2,140 names, and 391 are used. 18%.

And one single metric had 610,000 of 890,000 series:

```
shop_cart_duration{customer_id="...", pod="...", le="..."}
```

Somebody wanted to know if one large customer is slow. A good question! Now this customer number is in the trace, and the label is gone.

After: 74,000 series. 3,900 x 74 / 890 = **324**.

## 5. What was added

A good bill is no goal. The fault had been found by a customer. So new:

- Orders each minute against last week (1 series)
- Test from outside: login, search, cart, each minute from two places: 90 a month
- Dead man's switch to an outer service
- Three alarms from `slo-design`, instead of 130

## 6. After

| | Before | After |
|---|---|---|
| Logs | 5,300 | 1,087 |
| Metrics | 3,900 | 324 |
| Hosts | 1,700 | 1,100 (test environment out) |
| Traces | 500 | 500 |
| Test from outside | 0 | 90 |
| **Sum** | 11,400 | 3,101 |

The next fault, five weeks later: payment with one kind of card. The line "orders against last week" fell by 20%. Alarm after 7 minutes. No customer had called.

## 7. So that it stays

- Each team sees its own share each month: GB and series
- Limits: 5 GB a day, 20,000 series for a service. Above that, the collector throws away, **and** tells the team
- In the template for pull requests: "New label? How many values?"

## What to notice

- The most expensive line contained the largest hole.
- 82% came from three services, and 69% of the series from one label.
- It became cheaper, and it finds more. Both, because somebody asked: who reads this?

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
