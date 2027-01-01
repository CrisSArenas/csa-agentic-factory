# Playbook: build or rebuild a network

**Result:** people and systems reach what they need, everything else is closed, and somebody else can understand it.

| Step | Do | Skill or agent | Done when |
|---|---|---|---|
| 1 | Who needs to reach what? | `network-design`, `network-lead` | A table: from, to, why |
| 2 | Write down what is there today | `network-architect` | Drawing and saved settings of every device |
| 3 | Plan the addresses | `ip-planning` | Room to grow, no overlap |
| 4 | Zones, routes and switches | `routing`, `switching` | Failure of one device is covered where it matters |
| 5 | Rules between the zones | `firewall-rules` | Each rule has a reason and an owner |
| 6 | Names and certificates | `dns`, `tls-certificates` | Renewal runs by itself, with an alarm |
| 7 | Access from outside | `vpn-zero-trust` | Each person, each device, second factor |
| 8 | Try it in a small part first | `network-automation` | The old settings can be put back |
| 9 | **Ask:** a time window for the change | owner | Somebody is on site or can get in another way |
| 10 | Change, and check the table from step 1 | `network-troubleshooting` | Allowed works, forbidden does not |
| 11 | Second look | `network-security-review` | Nothing serious is open |

**Before each change at a distance:** make sure that you can still get in if you lock yourself out.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
