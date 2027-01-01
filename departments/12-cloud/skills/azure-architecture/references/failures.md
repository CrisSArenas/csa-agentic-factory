# Azure designs that fall over

## A. "High availability", and it is none

| On paper | Really |
|---|---|
| Three copies of the app | The plan is not zone-redundant. All three are in one house |
| GRS storage | The copy is minutes behind, and nobody has decided who switches over |
| Two regions behind Front Door | Both need the same Key Vault, or the same login app, in region 1 |
| Database with a standby | In the **same** zone, chosen when it was made |
| A SKU "Basic" in the middle of the chain | The smallest promise decides for all |

Multiply the promises of all services in the chain: 0.9995 x 0.9999 x 0.999 x 0.9995 = 0.9979. That are about 18 hours a year, if they fail one after the other.

## B. The way out

A program in a private network calls others. Each instance has only 128 ports for each target address, if it goes out through the normal way of App Service. At load: strange timeouts that disappear when it is quiet.

- NAT gateway: 64,512 ports for each address.
- Reuse connections: one `HttpClient`, and not one for each request.
- New networks have no way out at all, if you do not build one.

## C. DNS for private endpoints

The classic. From the program, `shopdb.database.windows.net` must lead to `10.x`. From the office too.

| Mistake | Effect |
|---|---|
| Zone `privatelink...` exists in five subscriptions | Each knows only some names |
| Zone is not linked to the network | The public address comes back, and is refused |
| The office asks its own DNS server | Needs forwarding to the DNS Private Resolver |
| The endpoint was made new | The old address is still in the zone |

One place owns all these zones. A policy writes the entries.

## D. One plan for everything

Nine apps in one App Service plan, because it is cheap. One of them has a leak. All nine are slow. Separate: production from test, and the important one from the others.

## E. Cosmos DB

- Partition key `date` or `country`: one hot place, 429 although "there is enough".
- A question without the key goes to **all** partitions, and costs so much.
- Strict consistency over two regions: double price, slow writing.
- Everything in one document that grows: 2 MB is the end.

## F. Functions

- A trigger on Blob Storage in the old way (looking through the container): late, and some are missed. Take Event Grid.
- The function is done twice. Service Bus gives the message again, if the lock ends.
- Hundreds of copies, and the database has 200 connections. A limit for the number of copies.

## G. Identity

- A user account of an employee in the pipeline: with the enforced second factor, this no longer works. Workload identity federation.
- One managed identity for all programs: then all may do everything. One for each.
- System-assigned or own? Own (user-assigned), if the right must exist **before** the program, or if it is often made new.
- The role was given at the subscription, and not at the one storage account.

## H. Cost by design

| Design | What happens |
|---|---|
| All logs of all things into Log Analytics | The second largest line in the bill. Choose, and use cheaper tables for the rest |
| A firewall for one application | More expensive than the application |
| Private endpoints by the hundreds | By hour and GB each |
| Traffic between regions, because the database is over there | By GB, and 30 ms for each question |
| Test environments like production, day and night | Two thirds of the hours are nights and weekends |

## I. Difficult to change later

Region. Zones of some services. Address ranges. Partition key. Names that are unique in the world (storage, Key Vault, and a deleted vault keeps its name for up to 90 days). The tenant. The kind of database.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
