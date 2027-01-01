---
name: gcp-operations
description: "Finds and repairs faults in running Google Cloud systems with gcloud, Cloud Logging, Cloud Monitoring and audit logs, read-only first. Use when something on Google Cloud is down, slow, throttled or refused: Cloud Run that does not start, 429 or 503, Cloud SQL connections, GKE nodes, Pub/Sub backlog, quota errors, load balancer 502, or to find out who changed something."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Google Cloud operations

In Google Cloud almost everything ends in **one** place: Cloud Logging. Requests, errors, and also who changed what. So the most valuable skill is asking this log a good, narrow question. The second one: knowing in which project you are.

## When to use

- Something on Google Cloud is down, slow, or refuses
- "Who has changed this?"
- Quotas, 429, backlog in Pub/Sub
- Regular care: recommendations, unused things, versions
- For a new design use `gcp-architecture`. For rights use `cloud-identity`

## Safety first

| Free to do | Needs a yes |
|---|---|
| `describe`, `list`, `logging read`, metrics | `deploy`, `update`, `delete`, `restart`, moving traffic |
| | `gcloud sql` with restart, failover, or restore |

First, always:

```
gcloud config list --format='value(core.account,core.project)'
```

Better: write `--project=NAME` into every command. The project that is set in the background is the cause of most accidents.

## Steps

### 1. Is it us, or Google?

The page for Service Health in the console shows problems in **your** projects. The public page is often later.

### 2. Since when, and what changed?

```
gcloud logging read 'logName:"cloudaudit.googleapis.com%2Factivity" AND severity>=NOTICE' \
  --project=P --freshness=6h --limit=50 \
  --format='table(timestamp,protoPayload.authenticationInfo.principalEmail,protoPayload.methodName,protoPayload.resourceName)'
```

Administration is always logged, for 400 days. Reading data: only if switched on.

### 3. Follow the request

Load balancer -> service -> database, queue, others. At each step: number, errors, p95. The load balancer writes the field `statusDetails`, which says in one word why: `backend_timeout`, `failed_to_connect_to_backend`, `denied_by_security_policy`.

### 4. Ask the service

See [queries](references/queries.md) for reading, and [failures](references/failures.md) for the typical signs.

### 5. Is it a limit?

`RESOURCE_EXHAUSTED`, `Quota exceeded for quota metric ...`, 429. The message names the quota. It is for a project, a region, **and a minute**. In the console: "Quotas", sorted by use.

### 6. Two causes, one cheap test

### 7. Stop the pain, with a yes

Cloud Run: traffic back to the revision before. This takes seconds, and it is almost always the best first step:

```
gcloud run services update-traffic S --to-revisions=S-00041-abc=100 --project=P --region=R
```

Others: more copies, switch off a function by flag, pause a subscription.

### 8. Into the code

And take away the fixed revision again, otherwise the next release does nothing, and nobody knows why.

### 9. Prove it, and learn

The same number, a real request, an alarm that would have been earlier.

## Done when

- The cause is one sentence, with number, time and source
- Numbers as before, for an hour
- Traffic goes to the newest revision again
- The alarm was tried

## Common mistakes

- The wrong project.
- Searching logs over 30 days without a resource. Slow, and nobody finds anything.
- Raising the memory, because "container terminated". Read the exit code first.
- After going back: forgetting that traffic is now fixed.
- Asking for more quota, and not why it was used up.

## Files

| Open | When |
|---|---|
| [references/queries.md](references/queries.md) | Questions for logs and states |
| [references/failures.md](references/failures.md) | Cloud Run, load balancer, SQL, Pub/Sub, GKE, quotas |
| [references/example.md](references/example.md) | The release that did nothing |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
