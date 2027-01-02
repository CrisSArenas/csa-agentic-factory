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

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the network-troubleshooting skill. From HERE I cannot reach THERE. It worked until DATE.

> Use the firewall-rules skill. Here are our rules as a CSV file. Which ones are dangerous or useless?

> Use the tls-certificates skill. Make a list of all our certificates, and who renews them.

> Use the dns skill. We move our website next week. Plan it so that mail is not touched.

## The agents

| Agent | Job |
|---|---|
| `network-lead` | Leads network work: finds which layer a problem belongs to, splits changes between the network specialists, and decides the order, the time window and the way back. |
| `dns-specialist` | Manages DNS zones, resolvers, mail records and TLS certificates, and moves domains without an outage. |
| `firewall-specialist` | Writes, reviews, cleans and repairs firewall rules, security groups, network ACLs and host firewalls, by log and not by guess. |
| `load-balancer-specialist` | Designs and repairs load balancers, reverse proxies and CDNs, with honest health checks, right timeouts and releases without errors. |
| `network-architect` | Designs networks for offices, data centers, branches and clouds: zones, addresses, redundancy, connections and the plan for the move. |
| `network-automation-specialist` | Puts network configuration into git, checks it against rules, and rolls out changes in waves with Ansible, Nornir, NAPALM, NETCONF or a source of truth such as NetBox. |
| `routing-switching-specialist` | Configures, changes and repairs routers and switches: static routes, OSPF, BGP, VLANs, trunks, port channels and spanning tree, with filters and a timer that goes back. |
| `vpn-zero-trust-specialist` | Builds and repairs secure access for staff, administrators, suppliers and sites with IPsec, WireGuard, client VPN and access by identity. |

## Scripts

All are plain Python without extra packages, and they only read:

| Script | Question |
|---|---|
| `netcheck.py` | Which step of this connection is broken? |
| `ip_plan.py` | Does this address plan overlap, and what is free? |
| `rules_check.py` | Which firewall rules are dangerous, useless or without an owner? |
| `config_check.py` | Which devices do not follow our rules? |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `REQUEST.md` | `firewall-rules` |
| `rules.csv` | `firewall-rules` |
| `plan.csv` | `ip-planning` |
| `FLOWS.csv` | `network-design` |
| `CERTIFICATES.csv` | `tls-certificates` |

## Install only this department

In Claude Code:

```
/plugin install csa-networking --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
