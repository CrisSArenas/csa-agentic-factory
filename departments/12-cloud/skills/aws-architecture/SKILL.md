---
name: aws-architecture
description: "Designs systems on AWS: choosing compute, database, storage, queues and network, across zones and regions, with cost, limits and a failure plan. Use when designing or reviewing an application on AWS, choosing between Lambda, ECS, EKS and EC2, between Aurora, RDS and DynamoDB, SQS, SNS, EventBridge and Kinesis, planning multi-region, or preparing a well-architected review."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# AWS architecture

AWS has more than 200 services, and a good design uses eight of them. The art is not knowing them all. It is beginning with the load, the data and the failure, choosing the most boring thing that fits, and calculating the price **before** it is built.

## When to use

- A new system on AWS, or a review of one
- "Lambda or containers?" "DynamoDB or Aurora?"
- It must survive a zone or a region
- It is slow, expensive or fragile **by design**
- For accounts, login and rules for all: `landing-zone`. For a fault today: `aws-operations`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Drawing, calculating, reading, IaC without `apply` | Creating anything that costs, in any account |
| | Anything in production |

## Steps

### 1. Eight numbers first

Requests in a normal and in the busiest second. Size of one request. Data now, and growth each month. Share of reading. Allowed answer time. RPO and RTO. Budget each month. People who will run it. Without them, each proposal is taste. If nobody knows, write a guess, marked as one.

### 2. Draw the way of one request

And the way of the data. Each arrow gets: how often, how large, what if the other side is down?

### 3. Choose, from simple to special

| Need | First choice | Another, if |
|---|---|---|
| A web program or API | ECS on Fargate, behind a load balancer | Lambda: seldom used or very uneven. EKS: many teams and services |
| Something happens, then do a small thing | Lambda | Longer than its limit: Fargate task, Step Functions |
| Data with relations | Aurora PostgreSQL, or RDS for small things | |
| One key, very many requests, known questions | DynamoDB | Questions are still open: stay with SQL |
| Files | S3 | A program needs a file system: EFS, FSx |
| Do it later | SQS, with a queue for failures | Several receivers: SNS or EventBridge in front |
| A flow with steps | Step Functions | |
| A stream, order, reading again | Kinesis, MSK | |
| Cache | First none. Then CloudFront. Then ElastiCache | |

Details and reasons are in [decisions](references/decisions.md).

### 4. Network

Three zones. Public: only the load balancer. Private: programs. Isolated: databases. Endpoints for S3 and DynamoDB cost nothing, and take traffic away from the NAT gateway.

### 5. What if?

Write the table: thing, how it dies, what the user sees, what happens by itself, how long. One server, one zone, database switches over, a queue fills, a foreign API is slow, a limit of AWS is reached, somebody deletes something.

**A system must be able to go on without changing anything.** In a zone failure, everybody wants new machines at the same moment. So have enough running in the other two before.

### 6. Limits

Look at each service for its limits for an account, and at yours. Concurrent Lambdas, connections, requests each second for a key. Ask for more **weeks** before the large day.

### 7. Safety

Each program its own role. Nothing public except the entrance. Encryption with own keys where data demands it. Secrets in Secrets Manager or Parameter Store. WAF at the entrance. See `cloud-identity`.

### 8. Calculate

For a normal month, for the busiest, and for ten times as much. Do not forget: NAT (hours **and** GB), traffic between zones, logs, load balancers, public IPv4 addresses, backups, test environments. Which line grows fastest?

### 9. Review against the six pillars

Running it, safety, reliability, speed, cost, sustainability. For each one: the largest risk, and who accepts it.

### 10. Write it down

One picture, the table of choices with what was **not** chosen, the table of failures, the price. And as code.

## Done when

- Each box in the picture has a reason, and a number behind it
- The table of failures was tried for the three most likely ones
- The price for a normal month is known, and an alarm is set
- A second person has looked for the weakest point

## Common mistakes

- Microservices with five people.
- DynamoDB, and then the boss wants reports by any field.
- All three zones, and the NAT gateway in only one.
- Lambda with a database of 100 connections and no proxy between.
- Two regions, active on both sides, for an internal tool.
- Beginning with the service that was new at the last conference.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Compute, data, messages, network, regions |
| [references/failures.md](references/failures.md) | Patterns that look good and fall over |
| [references/example.md](references/example.md) | A ticket shop for 90 seconds each year |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
