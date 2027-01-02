---
name: gcp-architecture
description: "Designs systems on Google Cloud: choosing between Cloud Run, GKE and Compute Engine, between Cloud SQL, AlloyDB, Spanner, Firestore and Bigtable, Pub/Sub and Cloud Tasks, network, regions, identity and cost. Use when designing or reviewing an application on Google Cloud, for Shared VPC, private access, load balancers, BigQuery as part of a product, or a well-architected review."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Google Cloud architecture

Google Cloud has fewer services than the others, and a few of them are especially good: Cloud Run for containers, BigQuery for data, Pub/Sub for messages, one worldwide network. A good design here is mostly short. If yours has fifteen boxes, look at it again.

## When to use

- A new system on Google Cloud, or a review
- "Cloud Run or GKE?" "Cloud SQL, AlloyDB or Spanner?"
- Zones, regions, private access
- For projects, folders and rules of the company: `landing-zone`. For a fault today: `gcp-operations`. For BigQuery in depth: `bigquery-cost`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Drawing, calculating, Terraform `plan` | Creating anything |
| | Switching on APIs with costs, changes to Shared VPC or organization |

## Steps

### 1. Numbers first

Requests in the busiest second, size, data and growth, answer time, RPO and RTO, budget, people. Write guesses as guesses.

### 2. Draw the way of one request, and of the data

### 3. Choose, from simple to special

| Need | First choice | Another, if |
|---|---|---|
| Web program, API | Cloud Run service | Many teams, special networking: GKE Autopilot |
| A job that ends | Cloud Run job | Very large: Batch, Dataflow |
| Work from a queue, without HTTP | Cloud Run worker pool | It can be called by HTTP: a service with push |
| Relations | Cloud SQL for PostgreSQL | Heavy load, many readers: AlloyDB. Worldwide writing: Spanner |
| Documents for an app, live on the phone | Firestore | Much reporting: a database with SQL |
| Enormous amounts by one key | Bigtable | Below about a terabyte: something simpler |
| Files | Cloud Storage | Programs need a real file system: Filestore |
| Events to many | Pub/Sub | Order and replay over long times: Kafka |
| Do it later, with a speed and a time | Cloud Tasks | Only on a clock: Cloud Scheduler |
| Reports | BigQuery | Answers in milliseconds for an app: a database |
| Entrance | Global external load balancer, with CDN and Cloud Armor | One region, small: the address of Cloud Run itself |

Reasons: [decisions](references/decisions.md).

### 4. Cloud Run: set four things on purpose

- **Concurrency**: how many requests one copy takes at once (80 is the start value). One that calculates: 1 to 10. One that waits: 80 and more.
- **Largest number of copies**: what can the database bear? Copies x pool = connections.
- **Smallest number**: 1 or more, if the first visitor must not wait.
- **Processor**: only while a request runs, or always. Work after the answer needs "always".

### 5. Identity

Each service has its own service account, with a few rights. Never the default one. No keys: attached account inside, federation outside. Login of people to inner programs: Identity-Aware Proxy.

### 6. Network

Direct VPC egress from Cloud Run into the network. Private addresses for databases. Private Google Access, so that machines without a public address reach the Google services. Cloud NAT for everything else. Entrance only through the load balancer (`ingress: internal-and-cloud-load-balancing`).

### 7. Zones and regions

Cloud Run, Pub/Sub, Cloud Storage and regional GKE already live in several zones. **Cloud SQL only with high availability switched on.** For a second region: where is the writing database? That decides everything.

### 8. What if?

Table of failures. Plus limits: per project **and** region, and for APIs by the minute. A new project begins with small ones.

### 9. Calculate

Requests, seconds, storage, and then what is forgotten: traffic out to the internet, traffic between regions, logs by GB, load balancer by the hour, standby database (double), BigQuery without a limit for a query.

### 10. Review

The pillars of the framework: operation, safety, reliability, cost, speed, sustainability. The largest risk of each, with a name. Picture, choices, failures, price, code.

## Done when

- Each box has a number and a reason
- Copies x connections is below the limit of the database
- No key of a service account exists
- The three most likely failures were tried
- A budget alarm exists, and a limit for BigQuery

## Common mistakes

- GKE for four services.
- Cloud Run without an upper limit, in front of a small database.
- `Editor` for the default service account.
- Cloud SQL without high availability, in "production".
- Spanner, because it is famous, for 20 GB.
- Firestore, and then questions with sums over everything.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Compute, data, messages, network, regions |
| [references/failures.md](references/failures.md) | Designs that fall over |
| [references/example.md](references/example.md) | Photos from 9,000 construction sites |
