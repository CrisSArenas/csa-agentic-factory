# Google Cloud failures: sign, cause, proof, repair

## A. Cloud Run

| Sign | Cause | Repair |
|---|---|---|
| `failed to start and listen on the port defined by the PORT` | It listens on `127.0.0.1` or another port, or dies before. Most often: a missing setting | Log of this **revision**. Locally: `docker run -e PORT=8080 -p 8080:8080` |
| `exec format error` | Built on a Mac with ARM | `--platform linux/amd64`, or Cloud Build |
| 503, `The request failed because the instance could not start` | The same, at scaling | Look at the log of the new copy, and try it with the same memory on your computer |
| 429, `no available instance` | Largest number reached, or it cannot grow so quickly | Is the limit there on purpose (database)? |
| 504 | Longer than the time limit | Job or queue |
| `Memory limit of 512 MiB exceeded` | Too small, leak, or files in `/tmp`. **That is memory here** | More memory, stream files instead of storing them |
| First call slow | Cold start. Smallest number 1, startup CPU boost, smaller package | First measure which part is slow |
| Work after the answer does not happen | The processor is taken away | Cloud Tasks |
| 403 before the program | The caller has no `run.invoker`, or `ingress` does not allow this way | Give the caller `run.invoker`, or change `ingress`. Never `allUsers` as a quick way |
| The release is ready, and nothing changes | Traffic is fixed to an old revision | See [example](example.md) |

## B. Load balancer

| `statusDetails` | |
|---|---|
| `failed_to_connect_to_backend` | Firewall: the ranges `130.211.0.0/22` and `35.191.0.0/16` must come in |
| `backend_timeout` | Time limit of the backend service, 30 s by default |
| `backend_connection_closed_before_data_sent_to_client` | Keep-alive of the program is shorter than 620 s |
| `denied_by_security_policy` | Cloud Armor. Which rule? It is in the same line |
| Certificate stays at `PROVISIONING` | The name does not lead to the address yet, or a CAA record |

## C. Cloud SQL

| Sign | Cause |
|---|---|
| `remaining connection slots are reserved` | Too many. Copies x pool. See `gcp-architecture` |
| `password authentication failed` with login by identity | Name of the user without `.gserviceaccount.com`, role `cloudsql.instanceUser` is missing |
| `connection refused` or timeout from Cloud Run | No way into the network, or the connector without `cloudsql.client` |
| Disk grows, and nobody writes | Logs for point-in-time, or a replication slot that nobody reads |
| Short break at night | Maintenance. Set the window. Does the program connect again? |
| Everything slow at 10:00 | Query Insights. Then `sql-tuning` |

## D. Pub/Sub

| Sign | Cause |
|---|---|
| Age rises, receiver is idle | It refuses: 4xx, 5xx. Look at the answers to push |
| Age rises, receiver is full | Too few copies, or too slow |
| One message for hours | Broken, comes again. Dead-letter topic |
| Twice | Confirmed too late |
| Dead-letter topic is empty although things fail | The service account of Pub/Sub has no right to write there |
| Messages gone | The subscription did not exist when it was sent. Or older than the time they are kept |

## E. GKE

Pods: `kubernetes-troubleshooting`. Special here:

- Node is being replaced: automatic upgrade or repair. `gcloud container operations list`. Set windows for it.
- `Insufficient quota` or `ZONE_RESOURCE_POOL_EXHAUSTED`: no machines of this kind in this zone. Other kind, other zones.
- Autopilot changes requests to allowed sizes. Look at what is really there.
- No more addresses for pods: range too small. Add a second one.

## F. Quotas and refusals

| Code | |
|---|---|
| `RESOURCE_EXHAUSTED`, 429 | The text names the quota. By minute? Repeat with a growing pause. By number? Clean, or ask for more |
| `PERMISSION_DENIED`, 403 | `cloud-identity`, part C |
| `SERVICE_DISABLED` | The API is not switched on in this project |
| `FAILED_PRECONDITION` | Something is missing before. The text says what |
| `billing account ... disabled` | Payment failed, or someone took it away. Everything stops. **Hurry:** after some weeks things are deleted |

## G. Deleted by mistake

| | Back |
|---|---|
| Project | 30 days: `gcloud projects undelete`, with a yes |
| Object in Cloud Storage | Soft delete is on by default for 7 days, if nobody changed it |
| Service account | 30 days, with its **number** |
| Cloud SQL instance | Only if backups were kept after deleting, or by the final backup. Look today how it is set |
| BigQuery table | 7 days: `FOR SYSTEM_TIME AS OF`, or `bq cp table@time` |
| Secret, key version | A key waits 30 days by default before it is destroyed |

## H. Money, today

A budget sends emails. It does not stop anything, except where a spend cap is offered and set. Unknown machines, other regions: a stolen key. `cloud-identity`, part F.
