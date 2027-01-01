# Decisions in network design

## Which shape?

| Size and kind | Shape | Why |
|---|---|---|
| Up to about 100 people, one floor | Firewall pair (or one with a spare), switches, access points. The firewall routes between zones | Few parts. All rules in one place |
| Several floors or buildings | Two core switches that route, access switches with a link to each | One dead switch costs one floor at most |
| Data center, much traffic between servers | Leaf and spine, all links routed, and an overlay (VXLAN with EVPN) only if machines must move | Every path has the same length, and grows by adding |
| Many branches | The same template everywhere, tunnels over the internet, central rules | No special cases |
| Almost everything is in the cloud | Internet at each site, access by identity (`vpn-zero-trust`) | Nobody should travel through headquarters to reach a cloud service |

## Route or switch?

| Keep it layer 2 | Make it layer 3 |
|---|---|
| Inside one rack or one floor | Between racks, floors, buildings, sites |
| When an old system finds its partners only by broadcast | Everywhere else |

Each layer 2 area is a place where one mistake hits everybody. Spanning tree protects you, and it also switches links off. Routed links are all used, and they recover quickly.

## How much redundancy?

Calculate: `hours of standstill per year x price of one hour`. Compare with the price of the second part.

| Level | You have | A broken part means |
|---|---|---|
| 1 | Spare parts in the cupboard, and a saved configuration | Some hours |
| 2 | Two devices, two links, one provider | Seconds. But a digger in the street stops you |
| 3 | Two providers over **two different ways into the house** | Seconds, also with the digger |
| 4 | Two sites | The building may burn |

Example: one hour costs 6,000. Experience says 5 hours a year with level 1. That is 30,000 a year. Level 2 costs 14,000 a year, and brings it to half an hour (3,000). Worth it: 30,000 against 17,000. Level 3 costs another 11,000 to save 2,500. Not worth it here.

## Two devices: one active, or both?

| | One works, one waits | Both work |
|---|---|---|
| Good | Easy to understand and to repair | Uses what you paid for |
| Bad | The second one is paid and idle | If one dies, can the other carry **everything**? Mostly forgotten |

With both working, keep each below 50%. Firewalls in active-active are hard to debug, because the way there and the way back can differ. Choose active-passive unless you must not.

## Connection to the cloud

| Need | Choice |
|---|---|
| To start, tests, small load | VPN over the internet, with two tunnels |
| Steady speed, large amounts of data, calm | Private line of the provider (Direct Connect, ExpressRoute, Interconnect), **and** a VPN as the reserve |
| Many networks in the cloud | A hub: transit gateway, virtual WAN. Not connections from each to each |
| Two clouds | First ask if the systems must really talk all the time. Traffic between clouds costs money |

With n networks connected one by one, you need n x (n - 1) / 2 connections. 6 need 15, and 20 need 190. That is where the hub begins to pay.

## Wireless

- Measure on site, after the furniture is in. A plan on paper is a start, and no more.
- Plan for the number of **devices**, and not for the area. People have two or three each.
- Few network names: staff, guests, devices. Each name costs air time.
- Staff log in with a certificate or an account (802.1X), and not with one password for all.
- Guests get the internet and nothing else. They cannot see each other.

## Segments inside the data center

Zones protect from outside to inside. Inside a zone, an attacker moves on freely. Rules at each machine (security groups, host firewalls, micro-segmentation) stop that. Begin with databases and backups, and not with everything.

## IPv6

Plan addresses for it today, also if you switch it on later. Computers already speak it inside your network, whether you planned it or not. So filter it like IPv4. An open IPv6 beside a strict IPv4 is a common hole.

## Checked

Checked on 2027-01-01: [private addresses](https://www.rfc-editor.org/rfc/rfc1918), [VXLAN](https://www.rfc-editor.org/rfc/rfc7348), [IPv6 in companies](https://www.rfc-editor.org/rfc/rfc7381), [zero trust](https://csrc.nist.gov/pubs/sp/800/207/final). Limits such as 100 people or 50% are rules of thumb.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
