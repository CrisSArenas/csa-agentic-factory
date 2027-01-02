# AWS failures: sign, cause, proof, repair

## A. ECS: tasks stop

| `stoppedReason` | Cause | Repair |
|---|---|---|
| `Essential container in task exited` | The program. Code 1: its log. 137: memory | Repair the program, or give it more memory |
| `OutOfMemoryError: Container killed` | Limit too small, or a leak | Measure first |
| `Task failed ELB health checks` | Too slow at the start, wrong path, security group between balancer and task | Grace period. Ask the path by hand |
| `CannotPullContainerError` | No way to the registry (NAT or endpoints: `ecr.api`, `ecr.dkr`, **and S3**), rights of the **execution** role, tag is missing | Open the way, or correct role and tag |
| `ResourceInitializationError: unable to pull secrets` | Execution role, endpoint for Secrets Manager, wrong name | Role gets the right for this one secret, and the way is opened |
| `service ... is unable to consistently start tasks` | See the lines above | The circuit breaker goes back by itself, if it is on |
| No room: `RESOURCE:MEMORY` | EC2: no machine with room. Fargate: no capacity, or no address free | Smaller request, more machines, or another zone |

Two roles: the **execution** role starts it, the **task** role is for the program. They are confused every day.

## B. Lambda

| Sign | Cause | Repair |
|---|---|---|
| `Task timed out after N seconds` | Waits for something: database, no way out of the private network | Time limit for each call to others, shorter than that of the function |
| `Runtime exited ... signal: killed` | Memory | More. It also brings more processor |
| `Rate Exceeded`, 429 | Concurrency of the account or of the function | Who uses the others? Reserve for the important ones |
| First call slow | Cold start: large package, much at the beginning | Smaller, SnapStart, or some kept warm |
| Was called, and nothing happened | Asynchronous: repeated twice, then thrown away | Destination or queue for failures |
| Behind API Gateway: 502 | Answer in a wrong form, or larger than 6 MB | Answer with `statusCode`, `headers`, `body` as text. Large files by a signed link |

## C. Load balancer

| | Says |
|---|---|
| `ELB_5XX` 502 | The program closed the connection. Its keep-alive must be longer than the idle time of the balancer (60 s) |
| 503 | No healthy target |
| 504 | The program did not answer in time |
| 460 | The visitor left before |
| `Target_5XX` | The program itself. Its log |

Are they all ill at the same moment? Then the health check asks something common (the database). It should not.

## D. RDS and Aurora

| Sign | Cause | Repair |
|---|---|---|
| Processor 100% since 9:10 | A new query, or a plan that changed | Insights: which one? See `sql-tuning` |
| Slow at the same time each day, on a `t` class | Credits are empty | Another class |
| `too many connections` | Scaling in front | Proxy, pool, limit |
| `storage-full` | It stops writing | Enlarge, with a yes. It cannot get smaller again. Switch on automatic growing with a limit. Logs or replication slots? |
| Short break at night | Window for maintenance, or a switch over | `describe-events`. Does the program connect again by itself? |
| Everything is slow, processor is quiet | Locks, or the disk at its limit | Wait events |

## E. Queues

| Sign | Cause |
|---|---|
| Age grows, number grows | Too few receivers, or they fail |
| Age grows, number is small | One broken message comes again and again |
| The same thing done twice | Visibility too short |
| Queue for failures fills since Tuesday | The release of Tuesday. Repair, then bring them back (`start-message-move-task`), with a yes |

## F. Network

| Sign | Look at |
|---|---|
| Timeout | Security group, route, ACL (the way back: 1024 to 65535) |
| Only one zone | NAT, route table of this zone, subnet without free addresses |
| Out works "sometimes" | `ErrorPortAllocation` at the NAT: more than 55,000 connections to the same target. Reuse connections |
| Private name not found | Endpoint without private DNS, `enableDnsHostnames` |
| After a move: old address | The program remembers DNS too long (old Java) |

## G. The certificate

ACM renews by itself only if: it is **used**, and the DNS record for the check still exists. Someone has cleaned the zone? Then it ends after months, without a sound. For CloudFront, it must be in `us-east-1`.

## H. Money, today

Cost Explorer is a day late. Quicker: what was created today, in **all** regions? Unknown machines with GPU: a stolen key. `cloud-identity`, part F.

## I. Everything is refused at once

A new SCP, a boundary, a rotated secret, a KMS key that was switched off or is waiting to be deleted (`aws kms describe-key`: `PendingDeletion`). This can be stopped: `cancel-key-deletion`, with a yes.
