# Azure failures: sign, cause, proof, repair

## A. App Service

| Sign | Cause | Repair |
|---|---|---|
| 503 | The program does not start, or all copies are ill | Log stream. `WEBSITES_PORT` for containers |
| 502.3, 504 after 230 s | The front end of Azure hangs up after 230 seconds. Cannot be changed | Long work into a queue |
| Slow after each release | It starts cold | Slot, warm it up, then swap |
| The swap brought wrong settings | The setting was not marked as belonging to the slot | Mark it |
| Timeouts to the outside at load | SNAT ports | Reuse connections, NAT gateway |
| Slow, the processor is quiet | Another app in the same plan | Look at the **plan**, and not at the app |
| Key Vault reference stays empty | Identity, role, or firewall of the vault. The page of the setting shows the reason | |

## B. Container Apps

- Revision "Failed": wrong port, too slow at the start, image cannot be loaded (identity without `AcrPull`).
- `--type system` shows the reason, `console` what the program says.
- Scaled to zero: first request takes seconds. `minReplicas: 1`.
- Scales by HTTP, and the work comes from a queue: wrong rule.

## C. Functions

| Sign | Cause |
|---|---|
| The function is not there at all | Did not load: missing package, wrong version. Or the storage connection `AzureWebJobsStorage` is broken |
| Timer runs twice, or not | Two apps with the same storage and the same name, or the lock of the timer |
| Ended after 5 or 10 minutes | Time limit of the plan |
| Service Bus: message comes again | Work takes longer than the lock |
| "No job functions found" | Release without the right build |

## D. Azure SQL

| Sign | Cause | Repair |
|---|---|---|
| 40613, 40197, 49918: short break | Normal: it was moved | The program must try again. If it does not, **this** is the fault |
| 10928, 10929 | Limit of sessions or workers | Mostly slow queries, and not too many people |
| Serverless, first call fails | It was asleep | Longer patience, or no sleeping in production |
| `log_write_percent` 100 | Limit of this size | Smaller portions, other tier |
| `Login failed for user '<token-identified principal>'` | The identity has no user in **this** database | `CREATE USER [name] FROM EXTERNAL PROVIDER`, with a yes |
| "Client with IP ... is not allowed" | Firewall. Or: it goes the public way, although a private endpoint exists. DNS! | |

## E. Private endpoint

From the program (console): `nameresolver shopdb.database.windows.net`. Must show `10.x`.

- Public address: zone is missing, not linked, or the program does not use the DNS of the network.
- Right address, and timeout: security group, route through a firewall that refuses.
- Right address, and 403: the role. The network is then fine.

## F. Storage

| Code | |
|---|---|
| 403 `AuthorizationPermissionMismatch` | Login is right, the **data** role is missing |
| 403 `AuthorizationFailure` | Firewall of the storage |
| 403 `KeyBasedAuthenticationNotPermitted` | Keys are off. The program still uses them |
| 409 | Lock or lease |
| 503 `ServerBusy` | Too many on one part. Names with more variety at the beginning |

## G. Login of programs

- `AADSTS7000222`: the secret has **ended**. New one, and better: federation or managed identity.
- `AADSTS700016`: wrong tenant or app.
- `AADSTS50076`: second factor is demanded, for a user account in a pipeline. Workload identity.
- `AADSTS53003`: conditional access has refused. The sign-in log shows which rule.

## H. It cannot be changed or deleted

`ScopeLocked`: somebody put a lock on it. Ask why. `RequestDisallowedByPolicy`: the text names the policy. `SkuNotAvailable`: this size is not available in this region or zone at the moment. Another size, another zone, or ask for capacity.

## I. Deleted by mistake

| | Back until |
|---|---|
| Key Vault, its secrets | 7 to 90 days (soft delete) |
| Blob, container | As you set it. Look **before** |
| Azure SQL database | Restore of a deleted one, within the time of the backups |
| App Service | About 30 days: `az webapp deleted list` |
| Resource group | No. Each thing by its own way |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
