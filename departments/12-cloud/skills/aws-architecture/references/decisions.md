# AWS decisions

## Compute

| | Good | Know |
|---|---|---|
| Lambda | Nothing runs, nothing costs. Scales in seconds | A time limit for each call (30 minutes now, 15 for a long time before; look it up), up to 10 GB of memory. 1,000 at once for each account and region as a start, shared by **all** functions |
| ECS on Fargate | No machines. Containers as everywhere. Easy to understand | Costs also without visitors. New copies need about a minute |
| ECS Express Mode | The quick start of it: container in, address out | AWS recommends it instead of App Runner, which no longer takes new customers |
| ECS or EKS on EC2 | Cheaper for constant load, GPU, special machines | Somebody cares for machines. Karpenter or managed instances help |
| EKS | Everything of Kubernetes | See `kubernetes-design`. Upgrades twice a year |
| EC2 alone | Old programs, licenses, full control | Everything is yours |
| Batch | Many jobs, that may wait | |

When does Lambda become more expensive than a container? Calculate:

```
Lambda  = requests x seconds x GB x price for GB-second  +  requests x price
Fargate = copies x (vCPU x price + GB x price) x 730 hours
```

Few or very uneven requests: Lambda. Several busy hours each day, all year: Fargate. Graviton (ARM) is cheaper for both, if your libraries exist for it.

## Database

| Question | Answer |
|---|---|
| Is the kind of questions still open? | SQL. Always |
| Small, or a fixed budget | RDS PostgreSQL |
| More than some hundred GB, readers, quick switch over | Aurora |
| Very uneven, with long quiet times | Aurora Serverless v2. Look at the smallest size and the time to wake up |
| Key known, load enormous or unknown, few kinds of questions | DynamoDB. Write down **all** questions first, then the keys |
| Search in text | OpenSearch, filled from the main database. Small: PostgreSQL itself |
| Reports | Not on the production database. S3 with Athena, or Redshift |

Lambda and SQL: RDS Proxy between them, or the Data API.

## Messages

| | Use it for | Trap |
|---|---|---|
| SQS | One receiver works it off | A message can come twice. So the receiver must bear that |
| SQS FIFO | Order within a group | Less speed, and one broken message stops its group |
| SNS | The same message to many | Put an SQS behind each receiver |
| EventBridge | Events between teams, with rules, also from AWS itself | No promise about order |
| Kinesis, MSK | Streams, reading again, much data | Somebody cares for the number of shards |
| Step Functions | Flows with waiting, repeating, going back | Costs for each step. For very many short ones: Express |

Standard: **queue for failures** everywhere, with an alarm when something lies in it.

## Network

- NAT gateway: one in **each** zone for production. It costs by hour and by GB.
- Gateway endpoints for S3 and DynamoDB: free. Others: by hour and GB, and still often cheaper than NAT.
- Load balancer: ALB for HTTP, NLB for the rest, or fixed addresses.
- Between accounts: PrivateLink for one service, Transit Gateway for networks, VPC Lattice for services with login.

## How many regions?

| Level | RTO | Price, roughly |
|---|---|---|
| One region, three zones | Zone: seconds. Region: days | 1 |
| Plus backups in a second one | Hours to a day | 1.05 |
| Plus a small copy that is made larger | Under an hour | 1.2 to 1.4 |
| Both work | Minutes or less | 2 and more, and **much** more difficult: data in two places |

Level 2 is right for most. Level 4 only if somebody has signed for the cost, and the team can solve conflicts in data.

For switching over, use only things that work without changing: health checks in Route 53, and not "we quickly create machines".

## Checked

Checked on 2027-01-01: [limits of Lambda](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html), [App Runner: no new customers](https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html), [gateway endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html), [zones](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/availability-zones.html), [running on without changes](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/static-stability.html), [Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html). Price factors are rough values. Calculate your own.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
