# Hidden costs, line by line

## A. The bill has jumped

1. Which day? By day and service. A step: a change. A slope: growth. A peak: once, or an attack.
2. Which account, which region, which **kind of use**? "EC2" is not an answer. `NatGateway-Bytes` is.
3. What happened on this day? Log of changes, releases, new customer.
4. Is it a stolen key? Unknown region, GPU machines, from one day to the next: `security-incident`, now.
5. Is it only the bill? A yearly payment, the end of a discount, a contract that ended, a credit that is used up.

## B. Traffic

| Line | Cause | Repair |
|---|---|---|
| NAT, by GB | Machines load images, packages, files from storage through it | Endpoints for storage and registry |
| Between zones | Chatty services. Kafka. Kubernetes sends to any zone | Prefer the own zone |
| Between regions | Backup, logs, replication | Is it needed? Compressed? |
| Out to the internet | Videos, downloads | CDN, storage without this price |
| Public IPv4 addresses | By the hour, also if used | Fewer, IPv6, one load balancer for several things |

## C. Logs and monitoring

- Debug in production. Each request with the complete body.
- Without an end date: forever.
- The same logs in two systems.
- Own metrics with a user number as a label: 50,000 customers x 20 metrics = 1,000,000 time series.
- Requests for health: 2 a second x 300 pods = 52 million lines a day. Do not store them.

## D. Storage

| Cause | |
|---|---|
| Old versions without an end | `NoncurrentVersionExpiration`, or the same elsewhere |
| Uploads that broke off, invisible in the normal list | Rule: delete after 7 days |
| Snapshots of machines that no longer exist | |
| Cold class, and then read often | Getting it costs more than the saving |
| Millions of small files in a cold class | Smallest size and smallest time are counted |
| Soft delete for 90 days, with files that change daily | |

## E. Databases

- Standby and reading copies that nobody asks.
- Size from the day of the move, three years ago.
- Backup storage above the free part: 35 days x large changes.
- Serverless that never sleeps, because a monitor asks each minute.
- Storage cannot get smaller. New, and move.

## F. Kubernetes

Nodes are 25% used, because requests are four times too high. First repair the requests, then the nodes. See `kubernetes-design`. And load balancers: one for each service, 40 of them.

## G. Licences and marketplace

Windows and SQL Server by the hour can cost more than the machine. Own licences? Tools from the marketplace appear in the bill of the cloud, and nobody has asked for them for a year.

## H. AI

Tokens, GPU machines that wait at night, provisioned capacity that nobody uses, vector stores in the smallest size for each trial. And: an agent in a loop. Hard limits for each key.

## I. It came back

Cleaned in spring, the same in autumn. Cause: cleaning, and no rule. For each thing that you clean: what will prevent it? A default, a rule at creation, an alarm, an end date.

## J. The saving is not on the bill

| |
|---|
| A commitment was paid in advance, and now it covers fewer machines. The waste only moved |
| The machine is smaller, and there are now more of them |
| Deleted, but the snapshots remain |
| Another team grew at the same time. So always calculate for each customer or order |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
