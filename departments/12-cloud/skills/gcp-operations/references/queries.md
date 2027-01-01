# Reading questions for Google Cloud

All only read. `P` is the project, `R` the region.

## Logs

Always: resource, time, severity. Then the text.

```
gcloud logging read 'resource.type="cloud_run_revision" AND resource.labels.service_name="shop"
  AND severity>=ERROR' --project=P --freshness=1h --limit=100 \
  --format='value(timestamp,resource.labels.revision_name,textPayload,jsonPayload.message)'
```

| Want | Filter |
|---|---|
| Requests with an error | `httpRequest.status>=500` |
| Slow ones | `httpRequest.latency>"3s"` |
| Of the platform, and not of the program | `logName:"varlog%2Fsystem"` |
| One request through everything | `trace="projects/P/traces/ID"` |
| Load balancer, with the reason | `resource.type="http_load_balancer" AND jsonPayload.statusDetails!="response_sent_by_backend"` |

Counting by pattern is easier in Log Analytics with SQL:

```sql
SELECT resource.labels.revision_name AS revision, http_request.status AS status, COUNT(*) AS n,
       APPROX_QUANTILES(http_request.latency.seconds + http_request.latency.nanos / 1e9, 100)[OFFSET(95)] AS p95
FROM `P.global._Default._AllLogs`
WHERE timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 1 HOUR)
  AND resource.type = 'cloud_run_revision' AND http_request.status IS NOT NULL
GROUP BY 1, 2 ORDER BY n DESC
```

## Cloud Run

```
gcloud run services describe S --project=P --region=R \
  --format='yaml(status.latestReadyRevisionName,status.latestCreatedRevisionName,status.traffic,status.conditions)'
gcloud run revisions list --service=S --project=P --region=R --limit=5
```

If `latestCreated` and `latestReady` are different, the newest one does not start. If `traffic` names a revision, and not `latestRevision: true`, it is fixed.

For jobs: `gcloud run jobs executions list --job=J`.

## Cloud SQL

```
gcloud sql instances describe DB --project=P --format='yaml(state,settings.availabilityType,settings.tier,settings.storageAutoResize,maintenanceWindow)'
gcloud sql operations list --instance=DB --project=P --limit=10
```

Numbers: `database/cpu/utilization`, `database/disk/utilization`, `database/postgresql/num_backends`. Query Insights shows the expensive questions, and what they wait for.

## Load balancer: why, and how often?

```sql
SELECT JSON_VALUE(json_payload.statusDetails) AS reason, http_request.status AS status, COUNT(*) AS n
FROM `P.global._Default._AllLogs`
WHERE timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 1 HOUR)
  AND resource.type = 'http_load_balancer' AND http_request.status >= 400
GROUP BY 1, 2 ORDER BY n DESC
```

If the reason is `response_sent_by_backend`, the program itself has answered with this error. Everything else comes from the balancer, and the program may know nothing about it.

## GKE

```
gcloud container clusters describe C --project=P --location=R --format='yaml(currentMasterVersion,releaseChannel,maintenancePolicy,autopilot.enabled)'
gcloud container operations list --project=P --location=R --limit=10
```

Operations show upgrades and repairs of nodes, with the time. Compare it with the time of the fault. For pods, go on with `kubernetes-troubleshooting`.

## Pub/Sub

| Number | Says |
|---|---|
| `subscription/oldest_unacked_message_age` | How late are we? The most important one |
| `subscription/num_undelivered_messages` | How many wait |
| `subscription/dead_letter_message_count` | What is broken |
| `subscription/push_request_count`, by answer | What does the receiver say? |

## Who did it?

```
gcloud logging read 'protoPayload.resourceName:"shop-db" AND logName:"activity"' --project=P --freshness=7d \
  --format='table(timestamp,protoPayload.authenticationInfo.principalEmail,protoPayload.methodName)'
```

A service account as the author: then look at who used it. `serviceAccountDelegationInfo`, or the history of the pipeline.

## What exists?

```
gcloud asset search-all-resources --scope=organizations/ORG --query='state:RUNNING' --asset-types='compute.googleapis.com/Instance' --format='table(displayName,location,project)'
gcloud asset search-all-iam-policies --scope=organizations/ORG --query='policy:allUsers'
```

The second question is worth asking each month.

## Quotas

```
gcloud compute regions describe R --project=P --format='table(quotas.metric,quotas.usage,quotas.limit)'
```

For other services: console, or Cloud Monitoring `serviceruntime.googleapis.com/quota/...`.

## Checked

Checked on 2027-01-01: [limits of Cloud Run](https://cloud.google.com/run/quotas), [time limits](https://cloud.google.com/run/docs/configuring/request-timeout), [high availability in Cloud SQL](https://cloud.google.com/sql/docs/postgres/high-availability).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
