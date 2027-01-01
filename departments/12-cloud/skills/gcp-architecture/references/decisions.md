# Google Cloud decisions

## Compute

| | Good | Know |
|---|---|---|
| Cloud Run service | Any container, to zero, several requests at once in one copy | A request may last 60 minutes at most, 5 by default. Nothing stays on the disk |
| Cloud Run job | Runs once, in parallel parts, for hours or days | |
| Worker pool | Takes work from a queue, always on | No automatic scaling by HTTP. Plan the number, or control it |
| GKE Autopilot | Kubernetes without caring for nodes. You pay for what pods ask for | Requests must be right |
| GKE Standard | Own nodes, special things | `kubernetes-design` |
| Compute Engine | Old programs, licenses, GPU | Managed groups with health checks, and not single machines |
| Cloud Run functions | Short code for an event | It is Cloud Run below |

One container per service, with several requests at once: that is the difference to Lambda, where each copy does one. For programs that wait much, this is much cheaper.

## Database

| Question | Answer |
|---|---|
| Normal program | Cloud SQL PostgreSQL. With the connector and login by identity |
| PostgreSQL, but many readers, heavy load, or reports on it | AlloyDB |
| Writing in several parts of the world, and never wrong | Spanner. Keys must not rise (no number that counts up) |
| App on the phone, works offline, live | Firestore. First write down all questions |
| Time series, telemetry, hundreds of thousands of writes a second | Bigtable. The key decides everything |
| Cache | Memorystore (Valkey) |
| Analysis | BigQuery. Not as the database of a website |

## Messages

| | Pub/Sub | Cloud Tasks |
|---|---|---|
| Who decides? | The sender says: "this has happened". He does not know who listens | The sender says: "do exactly this, there, at this time" |
| Many receivers | Yes | No |
| Limit the speed | Hardly | Yes |
| Push to Cloud Run | 10 seconds to confirm by default, at most 10 minutes | Up to 30 minutes |
| Order | With a key | No |

Both: it can come twice. A queue for failures (dead-letter topic) always.

Eventarc brings events of Google services (a file has arrived) to Cloud Run.

## Entrance

| | For |
|---|---|
| Address of Cloud Run | Trials, inner services with login |
| Global external load balancer | Production for the world: CDN, Cloud Armor, several regions, one address |
| Regional | Law demands that encryption ends in the region |
| Internal | Between services in the network |
| Identity-Aware Proxy | Inner programs for employees, without a VPN |

## Network

- A network is **worldwide** here. Subnets belong to a region. So no connections between regions are needed.
- Shared VPC for several projects with a common network. Otherwise one for each project.
- Direct VPC egress instead of the old connector. Needs addresses: plan a subnet that is large enough.
- Private Service Connect for managed services and for other companies.

## Regions

| | RTO | Know |
|---|---|---|
| One region, high availability | A zone: about a minute for Cloud SQL | The normal case |
| Plus reading copy of the database elsewhere | An hour | Somebody must make it the main one. Practise |
| Two, Cloud Run in both | Minutes for reading | Writing still goes to one |
| Spanner, in several regions | Seconds | Price |

Cloud Storage: `dual-region` copies by itself, with a small delay.

## Which language for infrastructure?

Terraform is the usual one here. Google keeps good modules and blueprints. Look at the code before you take them, and fix the version.

## Checked

Checked on 2027-01-01: [time limits in Cloud Run](https://cloud.google.com/run/docs/configuring/request-timeout), [its limits](https://cloud.google.com/run/quotas), [high availability in Cloud SQL](https://cloud.google.com/sql/docs/postgres/high-availability), [framework](https://cloud.google.com/architecture/framework), [federation](https://cloud.google.com/iam/docs/workload-identity-federation).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
