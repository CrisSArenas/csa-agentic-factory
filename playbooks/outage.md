# Playbook: something is down

**Result:** users can work again, no damage is left behind, and it will not happen again in the same way.

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | What is broken, for whom, since when? | `incident`, `incident-responder` | One sentence and a level |
| 2 | Attack or stolen data possible? | `security-incident` | Yes: it leads from here, and nothing is cleaned up |
| 3 | What has changed in 24 hours? | `incident` | A list with times |
| 4 | **Ask** the lead, then limit the harm | `incident` | The sign is normal again |
| 5 | Tell the users, with the time of the next message | `incident` | Sent |
| 6 | Look in the right place | see below | The cause is proven |
| 7 | Damaged or missing data | `database-recovery` | Listed, repaired, checked by a second person |
| 8 | Repair it properly | `debugging`, `ship` | A test was red before and is green now |
| 9 | Review without blame | `incident`, `learn` | Three to five improvements with an owner |

| The sign | Open |
|---|---|
| Names are not found, connections hang | `network-troubleshooting`, `dns` |
| Certificate has ended | `tls-certificates` |
| Server full or slow | `linux-troubleshooting` |
| Pods restart | `kubernetes-troubleshooting` |
| Database slow or locked | `postgres-tuning`, `mysql-operations`, `sqlserver-operations` |
| Nobody knows which service | `distributed-tracing` |

**First limit, then search.** Going back to the last good version is nearly always quicker than the best idea.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
