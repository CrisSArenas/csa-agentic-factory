# Example: Sunday, 14:00, the app is dead

*Made up. The arithmetic is real.*

## 1. What we see

The mobile app shows "no connection". The website works. The monitoring is green.

```
$ openssl s_client -connect api.example.com:443 -servername api.example.com </dev/null | openssl x509 -noout -enddate
notAfter=Sep 14 11:59:59 GMT
```

It is 14 September. Ended two hours ago.

## 2. But it was renewed!

The log of the renewal: "success", on 15 August. On the disk lies a certificate until 13 November. So the service delivers something else than the disk.

| Check | Result |
|---|---|
| When did the proxy start? | 3 July. It has been running since then |
| Does the renewal tell it to load again? | There is a line for that. It calls `nginx`. Since June, the proxy has been HAProxy |

The renewal worked. The **last step** pointed to a program that no longer exists. And nobody saw it, because the monitoring looked at the file.

## 3. Back in four minutes

`reload` on proxy 1. Look from outside: until 13 November. But each second question still shows the old one: there are **two** proxies. The second too. At 14:09, everything is good.

Nobody had to switch off the check of certificates in the app, although this was proposed at 14:03.

## 4. How many others are there?

Monday. Four sources:

| Source | Found |
|---|---|
| Public lists for three domains | 38 |
| Cloud accounts | 21 |
| Scan of the inner networks, port 443, 8443, 636, 993 | 29 |
| People | 6 |
| **Together, without doubles** | **63** |

The old list had 17.

| State | Number |
|---|---|
| Automatic, and loaded automatically | 24 |
| Automatic, but loaded by hand or not at all | 11 |
| By hand | 22 |
| Nobody uses it anymore | 6 |

24 + 11 + 22 + 6 = 63.

## 5. What does "by hand" cost in the future?

Today, 22 certificates with up to 200 days: 22 x 365 / 200 = 40 renewals a year. From March 2029, with 47 days, renewed a week before the end, so each 40 days: 22 x 365 / 40 = **201** a year. That is almost one on each working day. This number ended the discussion about automation.

## 6. The order of work

1. The 11 that are not loaded: this week. These are the next Sundays.
2. The 6 without a use: switched off. One of them was for `test.example.com`, with real data behind it. That became its own task.
3. The 22 by hand, by effort: 15 behind load balancers of the cloud, in one day. 5 inner ones, with the own authority. 2 devices (printer, door system) that can do it only by hand. They have a note with two names and a date in the calendar.

## 7. The new alarm

A small program asks each address in the list, each hour, from **outside**, and on each server behind the name. Alarm at less than a quarter of the lifetime.

Test: a certificate with 6 days was installed on a test name. The alarm came after 4 days and 12 hours. 6 days x 0.75 = 4.5 days. Right.

## 8. After half a year

| | Before | After |
|---|---|---|
| Known | 17 of 63 | 58 of 58 |
| By hand | 22 | 2 |
| Outages because of certificates | 3 in the last year | 0 |

## What to notice

- "Renewal: success" and "the service delivers the new one" are two different sentences.
- The check must look at what the customer sees.
- Three quarters of the certificates had been unknown.
- The proposal to switch off the check came after three minutes. Under pressure, somebody always proposes it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
