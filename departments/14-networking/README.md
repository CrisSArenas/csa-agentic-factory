# 14 Networking

Designs, secures, repairs and automates networks, from the socket in the wall to the cloud. Every change has a second way in and a way back.

**Something does not connect right now?** Begin with `network-troubleshooting`. It finds the first broken step.

| You want to | Use |
|---|---|
| Find out where a connection breaks | `network-troubleshooting` |
| Plan a site, zones, redundancy | `network-design` |
| Choose addresses, repair overlaps | `ip-planning` |
| Send traffic the right way, OSPF, BGP | `routing` |
| Switches, VLANs, loops | `switching` |
| Open, close or clean firewall rules | `firewall-rules` |
| Names, domains, mail records | `dns` |
| Certificates | `tls-certificates` |
| Remote access, tunnels, suppliers | `vpn-zero-trust` |
| Several servers, 502, CDN | `load-balancing` |
| Backups, standards, mass changes | `network-automation` |

Agents: `network-lead`, `network-architect`, `routing-switching-specialist`, `firewall-specialist`, `dns-specialist`, `vpn-zero-trust-specialist`, `load-balancer-specialist`, `network-automation-specialist`.

## Scripts

All are plain Python without extra packages, and they only read:

| Script | Question |
|---|---|
| `netcheck.py` | Which step of this connection is broken? |
| `ip_plan.py` | Does this address plan overlap, and what is free? |
| `rules_check.py` | Which firewall rules are dangerous, useless or without an owner? |
| `config_check.py` | Which devices do not follow our rules? |

## Install only this department

In Claude Code:

```
/plugin install csa-networking --marketplace CrisSArenas/csa-agentic-factory
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
