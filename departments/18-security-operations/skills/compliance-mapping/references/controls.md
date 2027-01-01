# One list of measures

Use it as a start. Strike out, add, write it in your words. The column "fits to" names the **subject** in the frameworks. Put the exact numbers in from the text that you have bought, with its version.

| # | Measure | Evidence that makes itself | Fits to |
|---|---|---|---|
| 1 | List of systems, data, owners | Export each month, compared with the cloud and the directory | ISO, SOC 2, CIS 1-2, NIS2 |
| 2 | Strong login for all, that cannot be tricked for administrators | Report of the login service | all |
| 3 | Rights by role, looked at each quarter | Record of the review, with what was taken away | all |
| 4 | Who leaves, is closed within a day | Date of leaving against date of closing | all |
| 5 | Administrator rights for hours | Log of requests | ISO, SOC 2, DORA |
| 6 | Changes: second person, tests, history | Git platform | ISO, SOC 2, PCI |
| 7 | Updates by deadline | Numbers of `vulnerability-management` | all |
| 8 | Protection on laptops and servers | Coverage report | all |
| 9 | Encryption on disks and lines | Settings report | GDPR, PCI, ISO |
| 10 | Backup that cannot be deleted, restored each quarter | Record with time | all |
| 11 | Logs 12 months, apart | Line from eleven months ago | ISO, PCI, NIS2 |
| 12 | Alarms with people who look | Times, samples | SOC 2, NIS2, DORA |
| 13 | Plan for incidents, played twice a year | Record, tasks | all |
| 14 | Duties to report, with clocks | List, who decides | NIS2, DORA, GDPR, CRA |
| 15 | Plan for emergencies, tested | Real times | ISO, NIS2, DORA |
| 16 | Suppliers: list, class, checked, in the contract | Yearly look at the important ones | all |
| 17 | Security in building: scans, reviews, secrets | Pipeline | ISO, SOC 2, CRA |
| 18 | List of parts (SBOM) for products | For each release | CRA |
| 19 | Way for strangers to report holes | `security.txt`, answer within 3 days | CRA, ISO |
| 20 | Personal data: list, purpose, time of deletion | List, log of deletions | GDPR |
| 21 | Zones in the network | Table of trials | PCI, ISO, NIS2 |
| 22 | Training, short, each quarter, and a friendly trial | Share, reports of people | all |
| 23 | Risks, looked at twice a year by management | Record | ISO, NIS2, DORA |
| 24 | Trial from outside each year | Report, repaired | SOC 2, PCI, DORA |
| 25 | Exceptions with an end | List | all |

## How one line looks in full

```
M04  Leaving
We do:    personnel system closes the account on the last day, 18:00. Sessions end. Owner of apps changes.
Owner:    L. Meyer, IT
Evidence: query "left vs closed", on the 1st of each month, into /evidence/M04/
Goal:     100% within 24 hours
Last:     2026-12-01, 7 of 7
Exceptions: none
Fits to:  ISO annex A (numbers), SOC 2 CC6 (numbers), NIS2 art. 21 ...
```

## Evidence

A file that says: what, when, from which system, by which query, complete list and not only good examples. Protected against changes (`evidence-collection` has a script for that). Personal data as short as possible.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
