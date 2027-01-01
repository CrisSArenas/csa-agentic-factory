# Azure decisions

## Compute

| | Good | Know |
|---|---|---|
| App Service | Simple, slots for releases without a pause, login built in | You pay for the plan, also at night. All apps in a plan share it |
| Container Apps | Containers, to zero, scaling by queue, parts inside | Less to adjust than AKS. Zone redundancy must be chosen for the environment when it is made |
| Functions, Flex Consumption | Per call, with private network, some kept warm | Linux. Look at the limits for languages and regions |
| Functions, Premium or in Container Apps | Long, always warm | Costs without calls |
| AKS | Everything of Kubernetes | See `kubernetes-design`. AKS Automatic takes some work away |
| Virtual machines, scale sets | Old programs, licenses | Updates are yours |
| Static Web Apps | Website with a small API | |

Rule for teams without Kubernetes people: App Service for **one** program, Container Apps for **several** that talk to each other.

## Database

| | For |
|---|---|
| Azure SQL Database | The normal case for .NET and SQL Server. Serverless for uneven, Hyperscale for large |
| SQL Managed Instance | An old SQL Server with jobs, links and more than one database should move with few changes |
| PostgreSQL Flexible Server | The normal case otherwise. Burstable sizes have no high availability |
| Cosmos DB | One key, very large, several regions. Write the questions first, then the partition key. It cannot be changed simply |
| Azure Managed Redis | Cache. Azure Cache for Redis ends on 30 September 2028 for Basic, Standard and Premium |

## Messages

| | For |
|---|---|
| Service Bus | Orders, invoices: order, sessions, queue for failures, going back |
| Event Grid | "Something has happened", to many |
| Event Hubs | Streams, telemetry, speaks the Kafka protocol |
| Storage queue | Simple and cheap |

## Entrance

| | Where | Brings |
|---|---|---|
| Front Door | Worldwide | CDN, WAF, several regions, private way to the origin (Premium) |
| Application Gateway | One region, in the network | WAF, inner addresses |
| Load Balancer | TCP and UDP | |
| API Management | For APIs | Keys, limits, versions. The smallest size has no private network. The large ones are expensive |

Close the back door: the program accepts **only** traffic from your Front Door. By private link, or by the service tag **and** the header `X-Azure-FDID`.

## Traps in the SKU

| Service | Look at |
|---|---|
| App Service | Slots from Standard, zones from Premium v3 |
| Application Gateway | v2 only |
| Service Bus | Private endpoints only in Premium |
| Front Door | Private way to the origin only in Premium |
| Azure Firewall | Three sizes. Several hundred a month, before the first GB |
| Public addresses, Load Balancer | Standard. Basic has ended |
| Storage | LRS: one house. ZRS: three zones. GRS: a second region, with a delay, and **you** switch over |
| Key Vault | Purge protection on. Cannot be switched off later, and that is right |

These change often. Look at the page of the service on the day when you decide.

## Region pairs

Some services copy only into the paired region. Some new regions have no pair. Then plan the second place by yourself. Check for both: is each service there, in this SKU, and does your subscription have a limit there?

## Bicep or Terraform?

Bicep: only Azure, no state to care for, new things on the first day. Terraform: several clouds, or already known. For Entra and other providers: Terraform. Both are good. Do not mix them for the same things.

## Checked

Checked on 2027-01-01: [choosing compute](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/compute-decision-tree), [zones](https://learn.microsoft.com/en-us/azure/reliability/availability-zones-overview), [managed identities](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview), [way out of a network](https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/default-outbound-access), [Flex Consumption](https://learn.microsoft.com/en-us/azure/azure-functions/flex-consumption-plan), [end of Azure Cache for Redis](https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/retirement-faq), [Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/pillars).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
