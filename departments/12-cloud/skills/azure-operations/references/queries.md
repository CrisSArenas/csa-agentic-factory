# Reading questions for Azure

## Which log knows what?

| Question | Where |
|---|---|
| Who created, changed, deleted it? | Activity log (90 days, longer only if sent on) |
| What was the value before? | Resource Graph, `resourcechanges` (14 days) |
| Who logged in, and why was it refused? | Entra: sign-in logs |
| What did the program say? | Application Insights, Log Analytics |
| What did the service itself say? | Diagnostic settings. **Must be switched on before** |
| Who read this secret? | Key Vault: `AuditEvent`. Also only if switched on |

## Errors by kind, last hour

```kusto
requests
| where timestamp > ago(1h)
| summarize n = count(), failed = countif(success == false), p95 = percentile(duration, 95) by bin(timestamp, 5m), name
| where failed > 0 or p95 > 2000
| order by timestamp desc
```

## What does it wait for?

```kusto
dependencies
| where timestamp > ago(1h)
| summarize n = count(), failed = countif(success == false), p95 = percentile(duration, 95) by target, type
| order by p95 desc
```

In a workspace, the tables are called `AppRequests` and `AppDependencies`, and the columns begin with capitals.

## The new kind of error

```kusto
exceptions
| where timestamp > ago(1d)
| summarize now = countif(timestamp > ago(1h)), before = countif(timestamp <= ago(1h)) by problemId
| where now > 0 and before == 0
```

## Gateway: who refused?

```kusto
AGWAccessLogs
| where TimeGenerated > ago(1h) and HttpStatus >= 500
| summarize count() by HttpStatus, ServerStatus, BackendPoolName = tostring(split(ServerRouted, ":")[0]), ErrorInfo
```

`ServerStatus` empty and `HttpStatus` 502: the program did not answer. Both 500: it was the program.

## What changed in the last days?

```kusto
resourcechanges
| extend at = todatetime(properties.changeAttributes.timestamp), who = tostring(properties.changeAttributes.changedBy),
         what = tostring(properties.targetResourceId), changes = properties.changes
| where at > ago(2d) and what has "shop"
| project at, who, what, changes
| order by at desc
```

Run with `az graph query -q "..."`. It costs nothing.

## State of many things

```kusto
resources
| where type =~ 'microsoft.storage/storageaccounts'
| where properties.allowBlobPublicAccess == true or properties.allowSharedKeyAccess != false
| project name, resourceGroup, subscriptionId
```

## Secrets that end

```
az ad app list --all --query "[].{app:displayName, ends:passwordCredentials[].endDateTime}" -o json
az keyvault certificate list --vault-name V --query "[].{name:name, ends:attributes.expires}" -o table
```

Both show names and dates, and not the values.

## Container Apps, App Service, Functions

```
az containerapp revision list -n APP -g RG --query "[].{rev:name,active:properties.active,health:properties.healthState,state:properties.runningState,traffic:properties.trafficWeight}" -o table
az containerapp logs show -n APP -g RG --type system --tail 50
az webapp log tail -n APP -g RG
az functionapp function list -n APP -g RG --query "[].name" -o tsv
```

## SQL

```
az monitor metrics list --resource DB-ID --metric cpu_percent,log_write_percent,workers_percent,sessions_percent --interval PT5M -o table
```

`log_write_percent` at 100 with a quiet processor: writing is at the limit of this size. Inside: `sqlserver-operations`.

## Cost of looking

Log Analytics costs for what comes in, and for some tables also for reading. Always with a time. Logs can hold personal data.

## Checked

Checked on 2027-01-01: [ports for outgoing connections](https://learn.microsoft.com/en-us/azure/app-service/troubleshoot-intermittent-outbound-connection-errors), [way out of a network](https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/default-outbound-access), [locks](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources), [second factor for changes](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
