# Google Cloud designs that fall over

## A. Cloud Run opens 1,000 doors

Each copy has a pool of 10 connections. Largest number of copies: nobody has set it. A peak: 90 copies, 900 connections, the database allows 200.

```
copies x pool  <=  80% of max_connections
```

Example: 200 x 0.8 = 160. Pool 4, so at most 40 copies. Each with concurrency 80 are 3,200 requests at once. That is mostly enough. If not: a pooler (managed connection pooling, PgBouncer).

## B. Work after the answer

The program answers, and then goes on sending mail. Cloud Run takes the processor away after the answer. The mail comes in an hour, or never.

- Cloud Tasks for the second part. Or processor "always", and a smallest number of copies.

## C. Pub/Sub gives it twice

Processing needs 15 seconds, the time for confirming is 10. It is delivered again. Under load, everything three times.

- Longer time. Confirm only when done. Each receiver bears double messages.
- Push to a service that is at its limit: 429, it slows down, and the heap grows. Watch `oldest_unacked_message_age`.

## D. Rising keys

Spanner, Bigtable, and also names in Cloud Storage: keys with a date or a rising number at the front all go to the same machine.

- Spanner: UUID version 4, or bits turned around. Bigtable: first the device, then the time.

## E. Firestore as if it were SQL

- Counting everything: costs one reading for each group of index entries, and time. Keep the sum beside it.
- One document that many change at once: about one change a second is good, more gets slow. Split the counter.
- Rules that are open "for the test". The database stands on the internet. Rules with tests, before the first user.

## F. High availability that is none

| | |
|---|---|
| Cloud SQL without the switch "regional" | A zone dies, and the database with it |
| Managed group of machines in **one** zone | |
| The standby is not a reading copy. You pay for it, and it waits | That is right, and nobody has told the finance department |
| Login: everything needs one service in one region | |

Switching over in Cloud SQL cuts all connections. Does the program try again? Most faults after a switch are **there**.

## G. Identity

- Default service account with `Editor`: a hole in one program, and the whole project is open.
- One account for all services.
- Cloud Run with `allUsers` as invoker, because "the login did not work".
- Load balancer with Cloud Armor in front, and the address `run.app` is still open. Set `ingress`, and switch the default address off.

## H. Costs by design

| Design | What happens |
|---|---|
| A query in BigQuery behind each page view | 10,000 visitors a day x 20 GB. Cache, or a small table in PostgreSQL |
| No limit for the amount of data of a query | One `SELECT *` by a trainee |
| Logs of each request with the body | By GB. Exclude, or sample |
| Service in `europe-west1`, bucket in `us` | Each GB over the sea |
| Smallest number of copies 5, for 14 inner tools, in three stages | 210 copies that wait for nobody |

## I. Difficult to change later

Region of the project for App Engine and Firestore. Keys in Spanner and Bigtable. Address ranges. Project ID (never). Location of BigQuery data sets. Public or private address of a database: possible, and with a break.

## J. Too many projects, or too few

Everything in one: limits are shared, rights are wide. One for each tiny service: nobody has an overview. Application x stage is the right middle.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
