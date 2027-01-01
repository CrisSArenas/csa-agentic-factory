# Example: 23% more, explained in an hour

*Made up. The arithmetic is real.*

## 1. The question

> "April cost 48,200, and March 39,200. We have not grown. Please save 20%."

48,200 - 39,200 = 9,000, or 23%.

```
$ python3 scripts/cost_diff.py april.csv march.csv
        new         old        diff  what
     11,900       4,100      +7,800  EC2-Other
      6,300       3,900      +2,400  CloudWatch
      9,800      10,700        -900  RDS
      8,400       8,700        -300  EC2-Instances
     11,800      11,800          +0  (12 others)
     48,200      39,200      +9,000  sum
```

Two lines are 10,200 of it. The largest line (EC2) even got smaller. Whoever starts there, loses a day.

## 2. First line: EC2-Other, +7,800

By kind of use: `NatGateway-Bytes`. By day:

| | GB a day |
|---|---|
| Until 2 April | 1,100 |
| From 3 April | 6,900 |

A step. Not growth. What happened on 3 April? Release "new image service". It loads pictures from S3, changes them, and writes them back. All through the NAT gateway.

Test of the numbers: 5,800 GB more x 28 days x 0.048 = 7,795. Fits.

**Repair:** a gateway endpoint for S3. Free. 11 lines of Terraform, a route. With a yes, on Tuesday at 10:00. On Wednesday: 1,050 GB.

## 3. Second line: CloudWatch, +2,400

`DataProcessing-Bytes`, since 11 April. One group: `/shop/checkout`. 40 times larger than before.

`LOG_LEVEL=debug`, since a fault on 11 April, "only for today". In the lines: the complete cart, with names and addresses. So this is not only a question of money. The person for data protection is told, the log group is deleted after a yes, and kept for 7 days in future.

## 4. And the 20%?

The two repairs bring April back to the level of March. But the question was: 20%. Of which number? We agreed: of 39,200, so 7,840.

| Measure | A month | Work | Risk |
|---|---|---|---|
| Endpoint also for the registry. NAT falls below the level of March | 900 | 2 h | Low |
| Test environments off at night and on weekends | 2,900 | 2 days | Low |
| 31 disks without a machine. Snapshots first | 640 | 3 h | Low |
| Database of reports: two sizes down | 1,500 | 1 day | Middle: measured at month end |
| Storage: old versions after 30 days | 780 | 1 h | Low |
| **Sum** | 6,720 | | |
| Commitment for a year, on 65% of the lowest hour **after** all this | 1,450 | Signature | Bound |
| **All** | 8,170 | | |

20.8%. The order matters. Before the cleaning, the supplier of a tool had offered a commitment for three years. It was calculated from the use in April, and a third of this use no longer exists.

## 5. What was not done

- Smaller machines for the shop: would save 400, and at month end they are at 71%. No.
- Spot for the builds: 210 a month, two days of work. Later.

## 6. The bill of June

| | Promised | Seen |
|---|---|---|
| Bill | 31,030 | 31,900 |
| Difference | | 870 |

Where from? 12 of the 31 disks came back in May: a script makes them for each test, and forgets them. Now it cleans. In July: 31,100.

Orders in June: 9% more than in March. Cost for 1,000 orders: 392 before, 293 now.

## 7. So that it stays

- Alarm for strange days, for each account, to the owner. On 3 April, it would have come on the 4th: 200 instead of 7,800
- Debug in production has an end time
- On Mondays, ten minutes, the output of the script

## What to notice

- Differences instead of large lines: after ten minutes, the two causes were clear.
- The numbers were calculated again from use and price. Only then it is an explanation.
- The commitment came last.
- One of the two causes was a privacy problem that only the bill had noticed.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
