---
name: aws-operations
description: "Finds and repairs faults in running AWS systems with the CLI, CloudWatch, CloudTrail and Logs Insights, read-only first. Use when something on AWS is down, slow, throttled, full or refused: ECS tasks that stop, Lambda timeouts, 5xx at a load balancer, RDS at 100%, NAT or network problems, a queue that grows, a limit that is reached, or to find out who changed something."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# AWS operations

Almost every fault in AWS leaves three traces: a number in CloudWatch, a sentence in an event or log, and a name in CloudTrail. So do not guess. Ask in this order: what is broken, what changed, what does it wait for?

## When to use

- Something on AWS is down, slow, or refuses
- "Who has changed this?"
- A limit, a queue, a full disk, a bill that jumps today
- Regular care: updates, old versions, unused things
- For a new design use `aws-architecture`. For `AccessDenied` use `cloud-identity`

## Safety first

| Free to do | Needs a yes |
|---|---|
| `describe-*`, `list-*`, `get-*` (not secrets), Logs Insights, CloudTrail | Everything that changes: `update`, `delete`, `stop`, `reboot`, `put` |
| | Logs Insights over very large groups. It costs for each GB that is read |

Before the first command, always:

```
aws sts get-caller-identity --query '[Account,Arn]' --output text ; echo $AWS_REGION $AWS_PROFILE
```

Say which account and region this is. Half of the large accidents happened in the wrong one. Work with a role that can only read.

## Steps

### 1. Is it us, or AWS?

The Health Dashboard of the account (`aws health describe-events`, needs a support plan), and the public page. But do not wait for it. It is often later than your own numbers. One zone only? Compare by zone.

### 2. Since when, and what changed?

```
aws cloudtrail lookup-events --start-time 2026-05-04T08:00:00Z \
  --lookup-attributes AttributeKey=ReadOnly,AttributeValue=false \
  --query 'Events[].[EventTime,EventName,Username,Resources[0].ResourceName]' --output text
```

Events come some minutes late. Plus: releases, certificates, secrets that were rotated, the scheduled things. If a release fits: going back is the first proposal.

### 3. Follow the request from outside to inside

Entrance (Route 53, CloudFront) -> load balancer -> program -> database, queue, foreign API. At each step: how many, how many errors, how slow (p99, and not the average). The first step with bad numbers **from inside** is the place.

### 4. What does this service say?

The commands for each service are in [commands](references/commands.md), and the typical faults in [failures](references/failures.md). Read **events and stopped reasons** before logs.

### 5. Is it a limit?

`Throttl`, `Rate exceeded`, `LimitExceeded`, `TooManyRequests`, or a line that is exactly flat. Service Quotas shows the limit, CloudWatch the use.

### 6. Two causes, one cheap test

With "if this is true, I would see ...".

### 7. Stop the pain, with a yes

In this order: back to the version before, take the ill part out, more of it, switch off the function that hurts. Say what it costs, and how it goes back.

### 8. Repair it in the code

What was changed by hand is overwritten by Terraform or CloudFormation tomorrow. So today into the code.

### 9. Prove it, and learn

The same number as in step 3. A real request. Then: which alarm would have told us ten minutes earlier?

## Done when

- The cause is one sentence with a number, a time and a source
- The numbers are as before, for at least an hour
- The repair is in the code
- An alarm exists, and it was tried

## Common mistakes

- The wrong region. "All machines are gone!"
- The average of the answer time. It looks good while every hundredth person waits 20 seconds.
- Restarting a database that is only busy. Then its memory is empty too.
- Raising the limit, and not asking why it was reached.
- Printing secrets with `get-secret-value` into the terminal and the report.
- Alarm on "processor above 80%", and none on "orders are failing".

## Files

| Open | When |
|---|---|
| [references/commands.md](references/commands.md) | Reading, service by service |
| [references/failures.md](references/failures.md) | You see a sign: ECS, Lambda, ALB, RDS, SQS, network |
| [references/example.md](references/example.md) | A queue that grew each night |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
