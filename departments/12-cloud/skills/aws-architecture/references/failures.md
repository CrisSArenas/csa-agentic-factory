# AWS designs that fall over

## A. The scaling that kills the thing behind

Lambda goes from 10 to 800 copies in a minute. Each one opens a connection. The database has 200. Then **everything** stops, also what worked before.

- **See it before:** largest number in front x connections, against the limit behind.
- **Repair:** reserved concurrency for the function, RDS Proxy, or a queue between.

## B. A queue that eats itself

The receiver needs 40 seconds. The message becomes visible again after 30. So a second one begins the same. And a third. The load triples, and nothing gets ready.

- Visibility time: six times the time of the function. Extend it while working.
- Everything that is received must bear being done twice: a key for each job, written down.
- One broken message comes back forever: `maxReceiveCount`, and the queue for failures.

## C. Repeating makes it worse

Three layers, each repeats three times: 27 calls for one. Repeat only in **one** place, with growing pauses and some chance, and with an end. Behind it, a switch that opens when everything fails.

## D. A hot key

DynamoDB, key = date. All writing of today goes to one part. Limit: 1,000 writes and 3,000 reads each second for a part. The table "has enough capacity", and refuses.

- Key with many values. Date behind it. If you must: a number 0 to 9 at the end.

## E. Three zones, on paper

| Hidden single point |
|---|
| NAT gateway only in zone a |
| The cache is one node |
| Machines are spread, and each needs something from a file system in one zone |
| With a dead zone, the other two are at 130% |
| The job for cleaning runs on "the one" machine |

**Test:** take one zone away, in test, and count.

## F. Everything in the same region as the thing it should save

Backups, alarms, status page, pipelines. If the region has a problem, the alarm for it is silent, and the page that should tell it is gone too.

Also: some global services have their control in one region (IAM, Route 53: changes in `us-east-1`). Running goes on, **changing** perhaps not. So no plan that begins with "we create a role".

## G. Costs by design

| Design | What happens |
|---|---|
| S3 read through a NAT gateway | Each GB costs, and a free endpoint exists |
| Two services that talk a lot, in different zones | Each GB in both directions |
| Logs of every request, with the body, kept forever | Logs cost more than the program |
| A function that triggers itself: bucket in, same bucket out | Endless. Other bucket, or a prefix with a filter |
| Small files: 50 million objects with 4 KB | The requests cost more than the storage |
| Step Functions with a step for each of 3 million lines | Work in groups |

## H. Too much glue

20 functions, 12 queues, 8 rules, 3 people. Each part is simple, and nobody understands the whole. A request goes through 9 services, and the error is "somewhere". One program with clear modules is often better. Split when two **teams** disturb each other, and not before.

## I. Things that are difficult to change later

Look twice: region, keys of DynamoDB tables, address ranges, names of buckets, encryption of a database, number of shards for the order of messages, Cognito settings of a pool, format of events that others read.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
