# Playbook: start in the cloud

**Result:** accounts, network, rights, cost and logs are in order before the first application moves in.

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Why the cloud, and which one? | `cloud-lead` | Reasons and limits are written down |
| 2 | Structure of accounts | `landing-zone` | Production and tests are separated |
| 3 | People and machines sign in | `cloud-identity` | No shared accounts, second factor for all |
| 4 | Addresses and network | `ip-planning`, `network-design` | Nothing overlaps with the offices |
| 5 | Build it from files | `terraform-modules` | The same thing can be built twice |
| 6 | Logs into a safe account | `security-logging` | Nobody can delete them quietly |
| 7 | Budget and alarms for cost | `cloud-cost` | A made alarm has arrived |
| 8 | Look at it as an attacker would | `cloud-security-review` | Nothing serious is open |
| 9 | **Ask:** first application? | owner | A small one was chosen |
| 10 | Design and build it | `aws-architecture`, `azure-architecture` or `gcp-architecture` | It runs |
| 11 | Restore it in another place | `disaster-recovery` | Tried, with the time |

**Only one small website?** Then `edge-platforms` is enough, with steps 3 and 7.

**Ask the owner** before anything that costs money each month, and before the first real data goes there.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
