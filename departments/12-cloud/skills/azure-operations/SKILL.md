---
name: azure-operations
description: "Finds and repairs faults in running Azure systems with the CLI, Azure Monitor, KQL, Resource Graph and the activity log, read-only first. Use when something on Azure is down, slow, throttled or refused: App Service 502 or 503, Container Apps that do not start, Functions that do not run, SQL at its limit, private endpoint and DNS problems, 429, expired secrets, or to find out who changed something."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Azure operations

Azure writes down very much, but in different places: what somebody **did** is in the activity log, what the program said is in Log Analytics, who logged in is in Entra. If you know which question belongs to which place, most faults are found in ten minutes.

## When to use

- Something on Azure is down, slow, or refuses
- "Who has changed this?"
- 429, limits, expired secrets and certificates
- Regular care: advice from Azure, services that end, unused things
- For a new design use `azure-architecture`. For roles and login rights use `cloud-identity`

## Safety first

| Free to do | Needs a yes |
|---|---|
| `az ... show`, `list`, KQL, Resource Graph | `create`, `update`, `delete`, `restart`, `scale`, swapping slots |
| | Showing settings of apps: they can contain secrets. Only names: `--query "[].name"` |

First, always:

```
az account show --query '[name,id,user.name]' -o tsv
```

Say the subscription aloud. Then work with a reading role. For changes: PIM, with a reason.

## Steps

### 1. Is it us, or Azure?

Service Health shows problems in **your** regions, Resource Health the state of a single thing:

```
az rest --method get --url "https://management.azure.com/RESOURCE-ID/providers/Microsoft.ResourceHealth/availabilityStatuses/current?api-version=2023-07-01-preview" --query properties.summary
```

### 2. Since when, and what changed?

```
az monitor activity-log list --resource-group RG --offset 6h \
  --query "[?status.value=='Succeeded'].[eventTimestamp,caller,operationName.localizedValue,resourceId]" -o tsv
```

Resource Graph also keeps changes of settings for 14 days, with before and after (table `resourcechanges`). Plus: releases, secrets that ended, updates of the platform.

### 3. Follow the request

Front Door -> gateway -> program -> database, queue, others. For each: number, errors, p95. In Application Insights, one failed request shows the complete way, with the time of each step.

### 4. Ask the service

Commands and questions are in [queries](references/queries.md), typical faults in [failures](references/failures.md). In the portal, "Diagnose and solve problems" is better than its reputation.

### 5. Is it a limit?

429, `Throttled`, "DTU percentage", "Normalized RU", "SNAT". Or a flat line. Limits of the subscription: `az vm list-usage -l REGION -o table`, or the page "Quotas".

### 6. Two causes, one cheap test

### 7. Stop the pain, with a yes

Swap the slot back. Previous revision. More copies. One size up (at a database: short break). Say what it costs.

### 8. Into the code

Bicep or Terraform overwrites by-hand changes. Is there a lock on the resource? Somebody had a reason. Ask.

### 9. Prove it, and learn

The same number, a real request, an alarm that would have been earlier.

## Done when

- The cause is one sentence with number, time and source
- Numbers are as before for an hour
- The change is in the code
- The alarm was tried, and reaches a person

## Common mistakes

- The wrong subscription, because of a second login in another window.
- "Restart" as the first answer. It also deletes the files with the dump.
- Looking only into the log of the program. The gateway before it has refused.
- Searching in Log Analytics over 30 days, for a fault since an hour.
- A secret of an app registration that ends in the night of a holiday, and nobody was told.

## Files

| Open | When |
|---|---|
| [references/queries.md](references/queries.md) | KQL, Resource Graph and CLI for reading |
| [references/failures.md](references/failures.md) | App Service, containers, Functions, SQL, network, login |
| [references/example.md](references/example.md) | Every day at 10:04, the app stands still |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
