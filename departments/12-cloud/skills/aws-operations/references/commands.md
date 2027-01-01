# Reading commands for AWS

All only read. `--output table` is nice for people, `text` and `json` for further work.

## Entrance

| Question | Command |
|---|---|
| Which targets are healthy, and why not? | `aws elbv2 describe-target-health --target-group-arn ARN --query 'TargetHealthDescriptions[].[Target.Id,TargetHealth.State,TargetHealth.Reason,TargetHealth.Description]' --output table` |
| Errors of the balancer or of the program? | `HTTPCode_ELB_5XX_Count` against `HTTPCode_Target_5XX_Count` |
| Slow where? | `TargetResponseTime`, p99 |

A number from CloudWatch:

```
aws cloudwatch get-metric-statistics --namespace AWS/ApplicationELB --metric-name TargetResponseTime \
  --dimensions Name=LoadBalancer,Value=app/shop/50dc6c495c0c9188 --period 60 \
  --start-time 2026-05-04T08:00:00Z --end-time 2026-05-04T09:00:00Z --extended-statistics p99
```

## ECS

```
aws ecs describe-services --cluster C --services S \
  --query 'services[0].[runningCount,desiredCount,deployments[].[status,rolloutState,rolloutStateReason],events[0:5].message]'
aws ecs list-tasks --cluster C --service-name S --desired-status STOPPED --query taskArns
aws ecs describe-tasks --cluster C --tasks ARN --query 'tasks[].[stoppedReason,containers[].[name,exitCode,reason]]'
```

Stopped tasks can be read for about an hour. So look at once.

## Lambda

`Errors`, `Throttles`, `Duration` (p99), `ConcurrentExecutions`. And in the logs, the line `REPORT`:

```
filter @type = "REPORT"
| stats count() as n, max(@duration) as longest, pct(@duration, 99) as p99,
        max(@maxMemoryUsed/1000/1000) as used_mb, max(@memorySize/1000/1000) as mb,
        sum(strcontains(@message, "Init Duration")) as cold by bin(5m)
```

## Logs Insights

```
aws logs start-query --log-group-name G --start-time $(date -d '-30 min' +%s) --end-time $(date +%s) \
  --query-string 'fields @timestamp, @message | filter @message like /(?i)error|timeout/ | stats count() by substr(@message, 0, 80) | sort by count desc | limit 20'
aws logs get-query-results --query-id ID
```

Keep the time short. First count by pattern, then read single lines. Logs can contain personal data: do not copy them into reports.

## RDS and Aurora

| Question | Where |
|---|---|
| What happened? | `aws rds describe-events --source-type db-instance --source-identifier DB --duration 1440` |
| What does it wait for? | Database Insights or Performance Insights: average active sessions by wait |
| Numbers | `DatabaseConnections`, `FreeableMemory`, `FreeStorageSpace`, `ReadIOPS`, `DiskQueueDepth`, `BurstBalance`, `CPUCreditBalance` |
| What waits for the next window? | `aws rds describe-pending-maintenance-actions` |

Inside: `postgres-tuning`, `mysql-operations`.

## Queues and tables

| | |
|---|---|
| SQS | `ApproximateAgeOfOldestMessage`. More important than the number |
| Failures | `ApproximateNumberOfMessagesVisible` of the queue for failures |
| DynamoDB | `ThrottledRequests`, `ReadThrottleEvents`. Contributor Insights shows the hot keys |
| Kinesis | `GetRecords.IteratorAgeMilliseconds` |

## Network

| Question | Command |
|---|---|
| Can A reach B, by the settings? | VPC Reachability Analyzer. Costs a little for each run |
| What was refused? | VPC Flow Logs, `action = REJECT` |
| NAT at its limit? | `ErrorPortAllocation`, `PacketsDropCount` |
| Free addresses | `aws ec2 describe-subnets --query 'Subnets[].[SubnetId,AvailabilityZone,AvailableIpAddressCount]' --output table` |

Security groups remember connections, network ACLs do not: there, both directions count.

## Who did it?

`lookup-events` goes back 90 days, and knows only administration, and not reading of data. For more: Athena over the bucket of the log account.

| Field | Says |
|---|---|
| `userIdentity.arn` | Role and session. The name of the session is often the person or the pipeline |
| `sourceIPAddress` | An address, or the service that did it |
| `errorCode` | Empty: it worked |

## Limits

```
aws service-quotas list-service-quotas --service-code lambda --query 'Quotas[].[QuotaName,Value]' --output table
```

## Checked

Checked on 2027-01-01: [limits of Lambda](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html), [visibility in SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html), [AWS Health](https://docs.aws.amazon.com/health/latest/ug/what-is-aws-health.html).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
