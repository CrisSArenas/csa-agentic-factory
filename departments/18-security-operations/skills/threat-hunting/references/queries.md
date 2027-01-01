# Patterns for asking

The examples are in KQL. The idea works in each system.

## 1. Rare: who does what nobody else does?

```kusto
DeviceProcessEvents
| where Timestamp > ago(30d)
| summarize machines = dcount(DeviceId), times = count(), first = min(Timestamp), sample = any(ProcessCommandLine) by FileName, InitiatingProcessFileName
| where machines <= 2 and first > ago(7d)
| order by first desc
```

Programs that exist on one or two machines, and are new. In a company with equal laptops, this is a short list.

## 2. New: for this account

```kusto
let before = SigninLogs | where TimeGenerated between (ago(60d) .. ago(3d)) | distinct UserPrincipalName, Country = tostring(LocationDetails.countryOrRegion);
SigninLogs
| where TimeGenerated > ago(3d) and ResultType == 0
| extend Country = tostring(LocationDetails.countryOrRegion)
| join kind=leftanti before on UserPrincipalName, Country
| summarize count(), make_set(AppDisplayName) by UserPrincipalName, Country, IPAddress
```

## 3. Too regular: calls home

People are irregular, machines are not.

```kusto
DeviceNetworkEvents
| where Timestamp > ago(3d) and RemoteIPType == "Public"
| order by DeviceId, RemoteUrl, Timestamp asc
| extend gap = iff(DeviceId == prev(DeviceId) and RemoteUrl == prev(RemoteUrl), datetime_diff("second", Timestamp, prev(Timestamp)), int(null))
| summarize n = count(), middle = avg(gap), spread = stdev(gap) by DeviceId, RemoteUrl
| where n > 50 and spread < 0.1 * middle
```

Very many harmless programs are regular as well. So afterwards: visited by how many machines? One: look.

## 4. Too much

Amount by machine and day against its **own** middle of 30 days. Ten times more, and above 500 MB.

## 5. Wrong parent, wrong place

Word starts `powershell`. A program from `Downloads` or `Temp` makes a service. `svchost.exe` that does not lie in `System32`.

## 6. Wrong order

Failed 30 times, then success. New account, and within an hour in a powerful group. Backup deleted, and then many files changed.

## 7. One thing, two faces

One session with two addresses in two countries. One account on 14 machines within an hour. A service account that logs in with a screen.

## 8. Silence

Machines that sent each day, and nothing for two days. Agent switched off?

## Work with it

- Count first (`summarize count() by`), then look at lines
- Take away what you **know** is harmless, one after the other, and write it down
- Small window first, then 30 days
- Two or three signs together are much stronger than one
- Export the rest into a table with the columns: explanation, proof, by whom

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
