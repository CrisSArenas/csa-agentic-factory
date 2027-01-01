# Example: 90 seconds each year

*Made up. Prices are made up too. The arithmetic is real.*

## 1. The wish

A festival sells 60,000 tickets. Once a year, at 10:00. Last year, the shop was down for 50 minutes. "We want Kubernetes, in two regions."

## 2. The numbers

| | |
|---|---|
| Waiting at 10:00 | 180,000 people |
| They press "buy" | 120,000 in the first 90 seconds |
| Requests in the busiest second | 120,000 / 90 = 1,333 orders, and about 20,000 page views |
| The rest of the year | 2 in a second |
| RPO | 0 for sold tickets |
| Budget | 4,000 for the day, 300 for a normal month |
| People | 3 |

The important question: **what may never happen?** Two people with the same seat. That nobody waits? Not possible: 180,000 want 60,000.

So the task is not "be quick for all", but "be fair and never wrong".

## 3. Three designs

| | A: Kubernetes, 2 regions | B: larger of the old one | C: a waiting room |
|---|---|---|---|
| Idea | Carry everything | The same | Let only as many in as the heart can bear |
| Heart must do | 1,333 a second | 1,333 | 200 |
| Two seats sold twice? | Difficult with two regions | No | No |
| Normal month | 2,900 | 1,100 | 240 |
| People who understand it | 0 of 3 | 3 | 3 after a week |

C. With 200 in a second: 60,000 / 200 = 300 seconds. All tickets are sold in **5 minutes**, calmly.

## 4. The design

```
CloudFront + S3      page, pictures, and the waiting room. Carries 20,000/s without noticing
     |
API Gateway + Lambda gives each one a number (DynamoDB, one counter in 10 parts)
     |  every 5 s the page asks: "is it my turn?"  (answer from CloudFront, 2 s old)
ALB + Fargate        the shop: 12 copies, **started at 9:00**
     |
Aurora PostgreSQL    seats. Takes a seat with one UPDATE ... WHERE state = 'free'
     |
SQS -> Lambda        mail, PDF, accounting. May take ten minutes
```

Choices, and what was not taken:

| | Taken | Not taken |
|---|---|---|
| Seats | Aurora | DynamoDB: would work. But the team has reports and refunds in SQL |
| Shop | Fargate, started before | Autoscaling: 90 seconds are over before the first new copy is ready |
| Payment | By reservation: seat is held for 8 minutes | Paying and booking in one step: the payment provider does 150 a second |
| Regions | One, and a backup in a second | Two |

## 5. Limits, asked four weeks before

| | Needed | Was |
|---|---|---|
| Lambda at once | 2,500 | 1,000 |
| Payment provider | 200 a second | 150. Raised to 180, so **the door lets in 170** |

60,000 / 170 = 353 seconds, just below 6 minutes. This second limit was the real one. It was not in AWS at all.

## 6. Trial

With a tool, from 20 machines, in a copy, at night:

| Trial | Result |
|---|---|
| 1 | At 9,000 waiting, the counter refuses: one key for all. Now 10 parts |
| 2 | Good up to 200,000. But the page asks each second, and not each 5: a mistake in the page |
| 3 | 250,000 waiting, 170 a second through the door, database at 38%, no seat twice |
| 4 | Database switched over during the sale: 24 seconds of pause, the queue waits, nobody loses his place |

## 7. The day

| | |
|---|---|
| Waiting at 10:00 | 211,000 |
| Sold out | 10:06:10 |
| Errors | 31, all payments |
| Seats twice | 0 |
| Cost of the day | 640 |
| Afterwards | Shop back to 1 copy |

The complaints: many without a ticket, and nobody about the page. It showed a place and a time, and both were true.

## What to notice

- The question "what may never happen?" decided more than the 20,000 a second.
- The smallest limit stood in the contract of the payment provider.
- The waiting room made a small heart enough. No Kubernetes, no second region.
- Four trials found two mistakes that no review had seen.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
