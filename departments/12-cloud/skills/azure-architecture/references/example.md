# Example: a portal for patients, without one password

*Made up. Prices are made up. The arithmetic is real.*

## 1. The wish

A group of clinics wants a portal: appointments, letters as PDF, messages. 80,000 patients. Everything else there runs with Microsoft. Two developers, one person for operation.

First proposal of a supplier: AKS, a hub with a firewall, Cosmos DB, API Management. 7,400 a month.

## 2. Numbers

| | |
|---|---|
| Busiest hour | Monday, 9:00: 4,000 visits = 65,000 requests = 18 a second |
| Data | 40 GB in the database, 900 GB of PDFs |
| Lost at most | 15 minutes |
| Back after | 4 hours |
| Must prove | Data only in the country. Every access to a letter is written down. Keys under own control |
| Budget | 1,500 |

18 a second! That is one small machine. The proposal was made for 1,800.

## 3. The choice

| Box | Chosen, with SKU | Not chosen, because |
|---|---|---|
| Entrance | Front Door Premium with WAF | Standard has no private way to the origin |
| Program | App Service P0v3, 2 copies, zones | AKS: two developers. Container Apps: also good, but they know App Service |
| Database | Azure SQL, General Purpose serverless, zone-redundant | Cosmos DB: the data are full of relations |
| PDFs | Blob Storage, ZRS, own key | |
| Later | Service Bus Standard | Premium only for a private endpoint. Here only numbers of jobs are in it, no data of patients |
| Login of patients | Entra External ID | Own login: no |
| Network | One network, three private endpoints, NAT gateway | Hub and firewall: one application, no demand in the rules |

One point was discussed for an hour: Service Bus without a private endpoint. Decision: login by identity only, no patient data in messages, written down, and signed by the person for data protection.

## 4. No passwords

| From | To | How |
|---|---|---|
| Program | SQL | Managed identity, user in the database, only the roles `app_read`, `app_write` |
| Program | Blob | Managed identity, `Storage Blob Data Contributor` on **one** container. Keys off |
| Program | Service Bus | Managed identity, `Sender` on one queue |
| Pipeline | Azure | Federation with the repository, only from the environment `production` |
| Developers | Production | PIM: reading for 2 hours, with a reason |

In the settings of the program is no secret. In Key Vault: two, both of foreign services (SMS, printing).

The test: we gave the settings of production to the whole team. Nobody could do anything with them.

## 5. What if?

| What | What the patient sees | Tried |
|---|---|---|
| A copy of the program dies | Nothing | Yes |
| A zone is gone | 20 to 60 s of errors while the database switches | Yes, with a forced switch: 31 s |
| A developer deletes the container with PDFs | "Letter is not available at the moment" | Yes. Back with versions and soft delete: 12 minutes |
| The region is gone | Page with a telephone number | Restore in the second region: **6 h 20 min. Goal: 4 h** |

The last line failed. Where was the time? 900 GB of PDFs: 4 h. But: only letters of the last 90 days are needed at once, 70 GB. Now these have their own container with a copy in the second region. Second try: 1 h 50 min.

## 6. Price

| | Month |
|---|---|
| Front Door Premium | 330 |
| App Service, 2 copies | 130 |
| Database | 390 |
| Storage, copies | 60 |
| Network, endpoints, NAT | 75 |
| Logs, limited to 2 GB a day | 165 |
| Test environment, off at night | 140 |
| **Sum** | 1,290 |

Instead of 7,400.

## 7. After a year

The busiest Monday had 41 requests a second. Nothing was changed. One thing was wrong in the plan: logs grew to 9 GB a day, because somebody had switched on "verbose" for a search. The budget alarm came on the third day.

## What to notice

- 18 a second decided more than all wishes.
- The SKU was written at each box. Three times it changed the design.
- The exception without private endpoint has a reason and a name.
- Only the real test of the region found the 6 hours.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
