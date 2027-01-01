---
name: azure-architecture
description: "Designs systems on Azure: choosing between App Service, Container Apps, Functions, AKS and machines, between Azure SQL, PostgreSQL and Cosmos DB, messages, network, zones, regions and identity, with cost and a failure plan. Use when designing or reviewing an application on Azure, for private endpoints, hub and spoke, Front Door or Application Gateway, or a well-architected review."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Azure architecture

Azure is at home where a company already lives with Microsoft: one directory, one contract, one login for people and programs. Use exactly this advantage. A design in which no program has a password is possible here, and easier than elsewhere. The difficult part is the choice between five ways to run a container, and the sizes (SKU) that decide in secret what you get.

## When to use

- A new system on Azure, or a review
- "App Service, Container Apps, Functions or AKS?"
- It must survive a zone or a region
- Private access to data services
- For subscriptions, rules and login of the company: `landing-zone`. For a fault today: `azure-operations`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Drawing, calculating, Bicep or Terraform with `what-if` and `plan` | Creating anything |
| | Changes at networks or at Entra |

## Steps

### 1. Numbers first

Requests in the busiest second, data and growth, answer time, RPO and RTO, budget, people, and: **what must the company prove** (region, keys, certificates)? Write guesses down as guesses.

### 2. Draw the way of one request and of the data

With: how often, how large, and what if the other side is down.

### 3. Choose, from simple to special

| Need | First choice | Another, if |
|---|---|---|
| Web program or API | App Service | Container with several parts, or down to zero: Container Apps |
| Something happens, then do a small thing | Functions (Flex Consumption) | Long: Container Apps jobs, Durable Functions |
| Many teams, many services | AKS | |
| Relations | Azure SQL, or PostgreSQL Flexible Server | |
| One key, worldwide, enormous | Cosmos DB | Questions are open: stay with SQL |
| Files | Blob Storage | Windows programs need a drive: Azure Files |
| Do it later | Service Bus | Very simple and cheap: Storage queue. Events: Event Grid. Stream: Event Hubs |
| Entrance for the world | Front Door with WAF | Only one region, private: Application Gateway |

### 4. Look at the SKU, before you draw the next box

Many things exist only from a certain size: private network, zones, slots, autoscaling, SLA. Write the SKU **into** the picture. "App Service" alone says nothing. See [decisions](references/decisions.md).

### 5. No passwords

Each program gets a managed identity. Database, storage, queue, Key Vault and registry know it by role. Switch off the keys of the services (`allowSharedKeyAccess: false`, Entra only). Key Vault is then only for foreign things.

### 6. Network, as much as needed

| Level | For |
|---|---|
| Public addresses, login by identity, firewall of the service | Small, no sensitive data |
| Private endpoints for data, program with a way into the network | The normal case for production |
| Hub, firewall for everything that goes out | Rules demand it |

With private endpoints, **DNS** is the difficult part. Plan who owns the `privatelink` zones. And plan the way out: new networks have none by themselves.

### 7. Zones and regions

Zone-redundant where the service offers it. Some must be switched on **when creating**. Not every region has zones. A second region: backups first, and more only with numbers.

### 8. What if?

Table: thing, how it dies, what the user sees, what happens by itself. Plus limits of subscription and region. In some regions, certain machine sizes are not available for weeks: ask before.

### 9. Calculate

Normal, busiest, tenfold. Do not forget: Log Analytics by GB, firewall and gateways by hour, private endpoints, test environments, Defender. Existing licenses can lower the price (Hybrid Benefit).

### 10. Review

The five pillars: reliability, safety, cost, operation, speed. The largest risk in each, and who accepts it. Picture, choices, failures, price, and code.

## Done when

- Each box has a SKU, a reason and a number
- There is no secret that a managed identity could replace
- The three most likely failures were tried
- The price is known, and a budget alarm is set

## Common mistakes

- AKS for two containers.
- A SKU without zones, and "99.99%" in the presentation.
- Private endpoint built, and the public entrance left open.
- Cosmos DB with a partition key by which nobody asks.
- All secrets of all stages in one Key Vault.
- One App Service plan for production **and** test. They share the processor.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Compute, data, messages, entrance, SKU traps, regions |
| [references/failures.md](references/failures.md) | Designs that fall over |
| [references/example.md](references/example.md) | A portal for patients, without one password |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
